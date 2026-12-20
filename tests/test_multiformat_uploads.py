import io
import json
import time
from pathlib import Path

import docx
import openpyxl
import pymupdf
import pytest
from PIL import Image, ImageDraw
from pptx import Presentation

from backend.app.main import app


@pytest.fixture(scope="module")
def client():
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


def _upload_and_analyze(client, file_bytes: bytes, filename: str, mime: str):
    resp = client.post(
        "/api/upload",
        data={"file": (io.BytesIO(file_bytes), filename, mime)},
        content_type="multipart/form-data",
    )
    assert resp.status_code == 201, f"Upload failed for {filename}: {resp.get_json()}"
    rid = resp.get_json()["report_id"]

    an = client.post("/api/analyze", json={"report_id": rid, "language": "en"})
    assert an.status_code == 200

    for _ in range(80):
        st = client.get(f"/api/status/{rid}").get_json()
        if st["status"] == "completed":
            return client.get(f"/api/report/{rid}").get_json()
        if st["status"] == "error":
            pytest.fail(f"Analysis errored for {filename}: {st['error_message']}")
        time.sleep(0.2)
    pytest.fail(f"Analysis timed out for {filename}")


def test_real_pdf_upload(client):
    doc = pymupdf.open()
    page = doc.new_page()
    page.insert_text((50, 72), "Quarterly Operations Review - Q4 2026\nTotal Units Shipped: 1450\nCustomer Satisfaction: 94.5%\nRegion: Bengaluru, India")
    pdf_bytes = doc.tobytes()
    doc.close()

    rep = _upload_and_analyze(client, pdf_bytes, "ops_review.pdf", "application/pdf")
    comp = rep["comprehensive_analysis"]
    assert comp["file_overview"]["file_type"] == "PDF"
    assert "1450" in rep["pages"][0]["text"]
    assert "Operations Review" in rep["pages"][0]["text"]

    # Grounded Q&A
    qa = client.post("/api/ask", json={"report_id": rep["id"], "question": "How many units were shipped?"}).get_json()
    assert "1450" in qa["answer"]

    # Downloads
    assert client.get(f"/api/download/{rep['id']}?format=pdf&lang=en").data[:4] == b"%PDF"
    client.delete(f"/api/history/{rep['id']}")


def test_real_docx_upload(client):
    d = docx.Document()
    d.add_heading("Project Architecture Specification", level=1)
    d.add_paragraph("Prepared on 15-Dec-2026 by Engineering Team for Cloud Migration.")
    tbl = d.add_table(rows=3, cols=2)
    tbl.cell(0, 0).text = "Module"
    tbl.cell(0, 1).text = "Latency_ms"
    tbl.cell(1, 0).text = "OCR_Engine"
    tbl.cell(1, 1).text = "120"
    tbl.cell(2, 0).text = "NLP_Parser"
    tbl.cell(2, 1).text = "45"
    buf = io.BytesIO()
    d.save(buf)

    rep = _upload_and_analyze(
        client,
        buf.getvalue(),
        "architecture.docx",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    )
    comp = rep["comprehensive_analysis"]
    assert comp["file_overview"]["file_type"] == "DOCX"
    assert comp["file_overview"]["table_count"] == 1
    lat_stat = next(s for s in comp["statistical_analysis"]["numeric_columns"] if s["column"] == "Latency_ms")
    assert lat_stat["sum"] == 165.0
    assert lat_stat["mean"] == 82.5
    client.delete(f"/api/history/{rep['id']}")


def test_real_excel_xlsx_upload(client):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Sales_2026"
    ws.append(["Product", "Units", "Revenue"])
    ws.append(["WidgetA", 10, 500])
    ws.append(["WidgetB", 20, 1500])
    ws.append(["WidgetB", 20, 1500])  # intentional duplicate
    ws.append(["WidgetC", None, 1000])  # intentional missing cell

    ws2 = wb.create_sheet("Expenses")
    ws2.append(["Category", "Amount"])
    ws2.append(["Cloud", 400])
    ws2.append(["Storage", 200])

    buf = io.BytesIO()
    wb.save(buf)

    rep = _upload_and_analyze(
        client,
        buf.getvalue(),
        "financials.xlsx",
        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )
    comp = rep["comprehensive_analysis"]
    assert comp["file_overview"]["file_type"] == "XLSX"
    assert comp["file_overview"]["table_count"] == 2
    assert comp["statistical_analysis"]["total_duplicate_rows"] == 1
    assert comp["statistical_analysis"]["total_missing_cells"] == 1

    rev = next(s for s in comp["statistical_analysis"]["numeric_columns"] if s["column"] == "Revenue")
    assert rev["sum"] == 4500.0
    assert rev["mean"] == 1125.0

    # Excel export check
    xlsx_resp = client.get(f"/api/download/{rep['id']}?format=xlsx")
    assert xlsx_resp.status_code == 200
    assert xlsx_resp.data[:2] == b"PK"
    client.delete(f"/api/history/{rep['id']}")


def test_real_csv_upload(client):
    csv_text = "Department,Headcount,Budget\nEngineering,12,120000\nDesign,4,40000\nSupport,8,60000\n"
    rep = _upload_and_analyze(client, csv_text.encode("utf-8"), "departments.csv", "text/csv")
    comp = rep["comprehensive_analysis"]
    assert comp["file_overview"]["file_type"] == "CSV"
    assert comp["file_overview"]["total_rows"] == 3
    bud = next(s for s in comp["statistical_analysis"]["numeric_columns"] if s["column"] == "Budget")
    assert bud["sum"] == 220000.0
    qa = client.post("/api/ask", json={"report_id": rep["id"], "question": "What is the total Budget?"}).get_json()
    assert "220000" in qa["answer"]
    client.delete(f"/api/history/{rep['id']}")


def test_real_txt_and_md_upload(client):
    txt = "Annual Security Audit\nDate: 10-Nov-2026\nAll endpoints enforce TLS 1.3 and strict path sanitization.\nZero critical vulnerabilities observed."
    rep = _upload_and_analyze(client, txt.encode("utf-8"), "audit_notes.txt", "text/plain")
    comp = rep["comprehensive_analysis"]
    assert comp["file_overview"]["file_type"] == "TXT"
    assert "TLS 1.3" in rep["pages"][0]["text"]
    assert "10-Nov-2026" in comp["entities_and_references"]["dates"]
    client.delete(f"/api/history/{rep['id']}")

    md = "# Release Checklist\n- Build frontend\n- Verify OCR pipeline\n"
    rep_md = _upload_and_analyze(client, md.encode("utf-8"), "checklist.md", "text/markdown")
    assert rep_md["comprehensive_analysis"]["file_overview"]["file_type"] == "MD"
    client.delete(f"/api/history/{rep_md['id']}")


def test_real_json_and_xml_upload(client):
    payload = [
        {"sensor": "S1", "temp_c": 22.5, "status": "ok"},
        {"sensor": "S2", "temp_c": 25.5, "status": "ok", "alert": "high"},
    ]
    rep_j = _upload_and_analyze(client, json.dumps(payload).encode("utf-8"), "telemetry.json", "application/json")
    comp_j = rep_j["comprehensive_analysis"]
    assert comp_j["file_overview"]["file_type"] == "JSON"
    assert any("Inconsistent keys" in x for x in comp_j["inconsistencies_and_anomalies"])
    temp_stat = next(s for s in comp_j["statistical_analysis"]["numeric_columns"] if s["column"] == "temp_c")
    assert temp_stat["mean"] == 24.0
    client.delete(f"/api/history/{rep_j['id']}")

    xml_bytes = b"<inventory><item sku='A1'><qty>15</qty></item><item sku='A2'><qty>25</qty></item></inventory>"
    rep_x = _upload_and_analyze(client, xml_bytes, "inventory.xml", "application/xml")
    assert rep_x["comprehensive_analysis"]["file_overview"]["file_type"] == "XML"
    qty_stat = next(s for s in rep_x["comprehensive_analysis"]["statistical_analysis"]["numeric_columns"] if s["column"] == "qty")
    assert qty_stat["sum"] == 40.0
    client.delete(f"/api/history/{rep_x['id']}")


def test_real_pptx_and_image_upload(client):
    prs = Presentation()
    s1 = prs.slides.add_slide(prs.slide_layouts[1])
    s1.shapes.title.text = "AI Document Analyzer Overview"
    s1.placeholders[1].text = "Supports PDF, Word, Excel, CSV, JSON, XML, and OCR."
    s1.notes_slide.notes_text_frame.text = "Speaker reminder: demonstrate live file upload."
    buf = io.BytesIO()
    prs.save(buf)

    rep_p = _upload_and_analyze(
        client,
        buf.getvalue(),
        "deck.pptx",
        "application/vnd.openxmlformats-officedocument.presentationml.presentation",
    )
    comp_p = rep_p["comprehensive_analysis"]
    assert comp_p["file_overview"]["file_type"] == "PPTX"
    assert "AI Document Analyzer Overview" in rep_p["pages"][0]["text"]
    assert "Speaker reminder" in rep_p["pages"][0]["text"]
    client.delete(f"/api/history/{rep_p['id']}")

    # Image OCR test
    img = Image.new("RGB", (900, 300), color=(255, 255, 255))
    d = ImageDraw.Draw(img)
    d.text((40, 80), "INVOICE TOTAL: 4950 USD\nDATE: 2026-12-17", fill=(0, 0, 0))
    ibuf = io.BytesIO()
    img.save(ibuf, format="PNG")
    rep_i = _upload_and_analyze(client, ibuf.getvalue(), "invoice_scan.png", "image/png")
    assert "4950" in rep_i["pages"][0]["text"]
    client.delete(f"/api/history/{rep_i['id']}")


def test_corrupted_and_unsupported_rejected(client):
    bad_json = client.post(
        "/api/upload",
        data={"file": (io.BytesIO(b"{not valid json"), "broken.json", "application/json")},
        content_type="multipart/form-data",
    )
    assert bad_json.status_code == 400
    assert "Invalid JSON" in bad_json.get_json()["error"]

    bad_ext = client.post(
        "/api/upload",
        data={"file": (io.BytesIO(b"MZ..."), "program.exe", "application/octet-stream")},
        content_type="multipart/form-data",
    )
    assert bad_ext.status_code == 400
    assert "Unsupported" in bad_ext.get_json()["error"]


def test_10_audio_languages_and_dashboard_stats(client):
    import pymupdf

    doc = pymupdf.open()
    page = doc.new_page()
    page.insert_text((50, 60), "COMPLETE BLOOD COUNT REPORT", fontsize=14)
    page.insert_text((50, 90), "Haemoglobin 10.4 g/dL LOW 13.0 - 17.0 g/dL", fontsize=11)
    page.insert_text((50, 115), "WBC Count 7400 /cumm 4000 - 11000 /cumm", fontsize=11)
    page.insert_text((50, 140), "Platelet Count 125000 /cumm LOW 150000 - 450000 /cumm", fontsize=11)
    page.insert_text((50, 165), "Impression: Mild anaemia and thrombocytopenia; clinical correlation advised.", fontsize=11)
    rep = _upload_and_analyze(client, doc.tobytes(), "audio10_lab.pdf", "application/pdf")
    doc.close()
    rid = rep["id"]

    # Verify all 10 spoken audio languages generate real playable MP3 audio >= 50s while written report stays English
    expected_voices = [
        ("en", "en-IN", "neural_edge_tts"),
        ("kn", "kn-IN", "neural_edge_tts"),
        ("hi", "hi-IN", "neural_edge_tts"),
        ("te", "te-IN", "neural_edge_tts"),
        ("ta", "ta-IN", "neural_edge_tts"),
        ("ml", "ml-IN", "neural_edge_tts"),
        ("mr", "mr-IN", "neural_edge_tts"),
        ("bn", "bn-IN", "neural_edge_tts"),
        ("gu", "gu-IN", "neural_edge_tts"),
        ("pa", "pa-IN", "gtts"),
    ]
    for code, expected_loc, expected_prov in expected_voices:
        aud = client.post(f"/api/report/{rid}/audio-explanation", json={"lang": code, "rate": 0.96})
        assert aud.status_code == 200, f"Failed {code}: {aud.get_json()}"
        payload = aud.get_json()
        assert payload["audio_available"] is True
        assert payload["language_code"] == expected_loc
        assert payload["provider"] in (expected_prov, "gtts")
        assert payload["duration_seconds"] >= 50.0, f"{code} duration too short: {payload['duration_seconds']}"
        assert payload["insufficient_for_50s"] is False
        mp3_resp = client.get(payload["audio_url"])
        assert mp3_resp.status_code == 200
        assert len(mp3_resp.data) > 40000

    # Unsupported audio language rejected cleanly with 400
    bad_aud = client.post(f"/api/report/{rid}/audio-explanation", json={"lang": "fr"})
    assert bad_aud.status_code == 400

    hist = client.get("/api/history?include_samples=false").get_json()
    assert hist["stats"]["total_uploaded"] >= 1
    assert hist["stats"]["total_analysed"] >= 1
    assert all(not r["is_sample"] for r in hist["reports"])

    client.delete(f"/api/history/{rid}")

