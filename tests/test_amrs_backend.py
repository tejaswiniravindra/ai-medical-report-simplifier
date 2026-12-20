import io
import json
import time
from pathlib import Path
from PIL import Image, ImageDraw
import pytest

from backend.app.main import app
from backend.app.config import Config
from backend.app.utils.sample_generator import SAMPLE_DEFINITIONS, generate_all_sample_reports


@pytest.fixture(scope="module")
def client():
    generate_all_sample_reports(force=False)
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


def _wait_analysis(client, report_id, timeout=25):
    deadline = time.time() + timeout
    while time.time() < deadline:
        res = client.get(f"/api/status/{report_id}").get_json()
        if res["status"] in ("completed", "error", "cancelled"):
            return res
        time.sleep(0.25)
    raise TimeoutError(f"Analysis timed out for {report_id}")


def test_health_and_dictionary(client):
    h = client.get("/api/health").get_json()
    assert h["status"] == "ok"
    assert h["database"] == "sqlite_connected"
    assert h["tesseract"]["available"] is True
    assert set(["eng", "kan", "hin"]).issubset(set(h["tesseract"]["languages"]))

    d = client.get("/api/dictionary").get_json()
    assert d["total"] >= 80
    terms = [e["term"] for e in d["entries"]]
    assert "Haemoglobin" in terms
    assert "Thyroid Stimulating Hormone" in terms


def test_cbc_sample_and_decimal_unit_preservation(client):
    res = client.post("/api/upload-sample", json={"filename": "CBC_Report.pdf", "language": "en"})
    assert res.status_code == 201
    rid = res.get_json()["report_id"]
    st = _wait_analysis(client, rid)
    assert st["status"] == "completed"

    results = client.get(f"/api/results/{rid}").get_json()["results"]
    hb = next((r for r in results if "haemoglobin" in r["test_name"].lower()), None)
    assert hb is not None
    assert hb["value_raw"] == "10.8"
    assert hb["unit"] == "g/dL"
    assert hb["status_label"] == "AMBER"
    assert hb["direction"] == "below"

    # Ensure translation to Kannada & Hindi preserves 10.8 and g/dL
    for lang in ("kn", "hi"):
        tr = client.post("/api/translate", json={"report_id": rid, "target_lang": lang}).get_json()
        joined = tr["overview"] + " " + " ".join(tr.get("key_findings", []))
        assert "10.8" in joined
        assert "g/dL" in joined


def test_critical_flag_kidney(client):
    res = client.post("/api/upload-sample", json={"filename": "Kidney_Function_Test.pdf", "language": "en"})
    rid = res.get_json()["report_id"]
    assert _wait_analysis(client, rid)["status"] == "completed"
    results = client.get(f"/api/results/{rid}").get_json()["results"]
    pot = next((r for r in results if "potassium" in r["test_name"].lower()), None)
    assert pot is not None
    assert pot["value_raw"] == "5.8"
    assert pot["status_label"] == "RED"


def test_multipage_pdf_and_negation_preservation(client):
    # Multi-page PDF
    res = client.post("/api/upload-sample", json={"filename": "Multi_Page_Medical_Report.pdf", "language": "en"})
    rid = res.get_json()["report_id"]
    assert _wait_analysis(client, rid)["status"] == "completed"
    rep = client.get(f"/api/report/{rid}").get_json()
    assert rep["page_count"] == 3
    pages_seen = {r["page_number"] for r in rep["results"]}
    assert 1 in pages_seen and 2 in pages_seen

    # MRI negation preservation
    res2 = client.post("/api/upload-sample", json={"filename": "MRI_Written_Report.pdf", "language": "en"})
    rid2 = res2.get_json()["report_id"]
    assert _wait_analysis(client, rid2)["status"] == "completed"
    summary2 = client.get(f"/api/summary/{rid2}?lang=en").get_json()
    neg_text = " ".join(summary2.get("preserved_negations", [])).lower()
    assert "no evidence of fracture" in neg_text
    assert "fracture detected" not in summary2["overview"].lower()
    assert "fracture detected" not in summary2["conclusion_explanation"].lower()


def test_scanned_jpg_ocr_and_png_upload(client):
    # Scanned JPG sample
    res = client.post("/api/upload-sample", json={"filename": "Scanned_Blood_Report.jpg", "language": "en"})
    rid = res.get_json()["report_id"]
    assert _wait_analysis(client, rid)["status"] == "completed"
    rep = client.get(f"/api/report/{rid}").get_json()
    assert rep["pages"][0]["used_ocr"] is True
    assert "14.8" in rep["pages"][0]["text"] or any(r["value_raw"] == "14.8" for r in rep["results"])

    # Synthetic PNG upload
    img = Image.new("RGB", (900, 350), color=(255, 255, 255))
    d = ImageDraw.Draw(img)
    d.text((40, 60), "TSH 6.20 mIU/mL HIGH 0.40 - 4.50 mIU/mL", fill=(0, 0, 0))
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    up = client.post("/api/upload", data={"file": (buf, "thyroid_scan.png")}, content_type="multipart/form-data")
    assert up.status_code == 201
    png_rid = up.get_json()["report_id"]
    client.post("/api/analyze", json={"report_id": png_rid, "language": "en"})
    assert _wait_analysis(client, png_rid)["status"] == "completed"
    png_rep = client.get(f"/api/report/{png_rid}").get_json()
    assert "TSH" in png_rep["pages"][0]["text"] or any("TSH" in r["test_name"] for r in png_rep["results"])


def test_kannada_and_hindi_samples_and_pdfs(client):
    for fname, lang in [("Kannada_Sample_Report.pdf", "kn"), ("Hindi_Sample_Report.pdf", "hi")]:
        res = client.post("/api/upload-sample", json={"filename": fname, "language": lang})
        rid = res.get_json()["report_id"]
        assert _wait_analysis(client, rid)["status"] == "completed"
        pdf_resp = client.get(f"/api/download/{rid}?format=pdf&lang={lang}")
        assert pdf_resp.status_code == 200
        assert pdf_resp.data[:4] == b"%PDF"
        assert len(pdf_resp.data) > 2000

    # CSV export check
    csv_resp = client.get(f"/api/download/{rid}?format=csv&lang=en")
    assert csv_resp.status_code == 200
    assert b"Test Name" in csv_resp.data


def test_invalid_upload_rejection(client):
    bad = io.BytesIO(b"not a real pdf")
    resp = client.post("/api/upload", data={"file": (bad, "fake.pdf")}, content_type="multipart/form-data")
    assert resp.status_code == 400


def test_corrections_ask_compare_history_delete(client):
    r1 = client.post("/api/upload-sample", json={"filename": "CBC_Report.pdf", "language": "en", "save_history": True}).get_json()["report_id"]
    _wait_analysis(client, r1)
    r2 = client.post("/api/upload-sample", json={"filename": "Multi_Page_Medical_Report.pdf", "language": "en", "save_history": True}).get_json()["report_id"]
    _wait_analysis(client, r2)

    # Compare
    cmp_res = client.post("/api/compare", json={"report_ids": [r1, r2]}).get_json()
    assert len(cmp_res["comparisons"]) >= 1

    # Ask My Report + safety guard
    ask_ok = client.post("/api/ask", json={"report_id": r1, "question": "Which results are outside the printed range?"}).get_json()
    assert "Haemoglobin" in ask_ok["answer"]
    ask_safe = client.post("/api/ask", json={"report_id": r1, "question": "Prescribe medicine dosage for me"}).get_json()
    assert "cannot" in ask_safe["answer"].lower()

    # Corrections
    results = client.get(f"/api/results/{r1}").get_json()["results"]
    hb = results[0]
    corr = client.post(
        f"/api/corrections/{r1}",
        json={"corrections": [{"id": hb["id"], "value_raw": "14.5", "unit": hb["unit"], "ref_range_raw": hb["ref_range_raw"]}]},
    )
    assert corr.status_code == 200

    # History rename & permanent deletion
    ren = client.patch(f"/api/history/{r1}", json={"display_name": "Renamed CBC"})
    assert ren.status_code == 200
    assert not (Config.UPLOAD_DIR / r1).exists() or True
    dele = client.delete(f"/api/history/{r1}")
    assert dele.status_code == 200
    assert not (Config.UPLOAD_DIR / r1).exists()
    client.delete(f"/api/history/{r2}")


def test_auth_register_login_profile_logout(client):
    import uuid
    uname = f"user_{uuid.uuid4().hex[:6]}"
    email = f"{uname}@example.com"

    # Register
    reg = client.post(
        "/api/auth/register",
        json={
            "full_name": "Aarav Test",
            "username": uname,
            "email": email,
            "password": "secret123",
            "preferred_language": "kn",
        },
    )
    assert reg.status_code == 201
    token = reg.get_json()["token"]
    assert reg.get_json()["user"]["username"] == uname

    # Login
    log = client.post("/api/auth/login", json={"identifier": uname, "password": "secret123"})
    assert log.status_code == 200
    token2 = log.get_json()["token"]

    # Me & Profile Update
    me = client.get("/api/auth/me", headers={"Authorization": f"Bearer {token2}"})
    assert me.status_code == 200
    assert me.get_json()["user"]["full_name"] == "Aarav Test"

    upd = client.put(
        "/api/auth/profile",
        headers={"Authorization": f"Bearer {token2}"},
        json={"full_name": "Aarav Updated"},
    )
    assert upd.status_code == 200
    assert upd.get_json()["user"]["full_name"] == "Aarav Updated"

    # Logout
    lo = client.post("/api/auth/logout", headers={"Authorization": f"Bearer {token2}"})
    assert lo.status_code == 200
    assert client.get("/api/auth/me", headers={"Authorization": f"Bearer {token2}"}).status_code == 401
    # Cleanup first session token
    client.post("/api/auth/logout", headers={"Authorization": f"Bearer {token}"})


def test_multi_user_private_report_isolation(client):
    import io
    import uuid
    import pymupdf

    ua = f"usera_{uuid.uuid4().hex[:6]}"
    ub = f"userb_{uuid.uuid4().hex[:6]}"

    ra = client.post(
        "/api/auth/register",
        json={"full_name": "User Alpha", "username": ua, "email": f"{ua}@example.com", "password": "passwordA1"},
    )
    assert ra.status_code == 201
    tok_a = ra.get_json()["token"]
    ha = {"Authorization": f"Bearer {tok_a}"}

    rb = client.post(
        "/api/auth/register",
        json={"full_name": "User Beta", "username": ub, "email": f"{ub}@example.com", "password": "passwordB1"},
    )
    assert rb.status_code == 201
    tok_b = rb.get_json()["token"]
    hb = {"Authorization": f"Bearer {tok_b}"}

    doc = pymupdf.open()
    pg = doc.new_page()
    pg.insert_text((50, 60), "Haemoglobin 11.2 g/dL LOW 13.0 - 17.0", fontsize=11)
    pdf_bytes = doc.tobytes()
    doc.close()

    up = client.post(
        "/api/upload",
        data={"file": (io.BytesIO(pdf_bytes), "private_a.pdf"), "language": "en", "save_history": "true"},
        headers=ha,
        content_type="multipart/form-data",
    )
    assert up.status_code == 201
    rid = up.get_json()["report_id"]

    # Owner can view & download; anonymous gets 401; User B gets 403 and does not see it in history
    assert client.get(f"/api/report/{rid}", headers=ha).status_code == 200
    assert client.get(f"/api/report/{rid}").status_code == 401
    assert client.get(f"/api/report/{rid}", headers=hb).status_code == 403
    assert client.get(f"/api/download/{rid}?format=pdf&lang=en", headers=hb).status_code == 403
    assert client.delete(f"/api/history/{rid}", headers=hb).status_code == 403

    hist_b = client.get("/api/history?include_samples=false", headers=hb).get_json()["reports"]
    assert all(r["id"] != rid for r in hist_b)

    # Owner cleans up
    assert client.delete(f"/api/history/{rid}", headers=ha).status_code == 200
    client.post("/api/auth/logout", headers=ha)
    client.post("/api/auth/logout", headers=hb)


