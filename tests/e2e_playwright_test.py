import os
import pathlib
import subprocess
import sys
import tempfile
import time
import uuid

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:5173")


def _make_columnar_medical_pdf(out_path: pathlib.Path, hb_val: str = "10.6", date_str: str = "18-12-2026") -> None:
    py_exe = pathlib.Path(__file__).resolve().parent.parent / ".venv" / "Scripts" / "python.exe"
    script = (
        "import fitz\n"
        "doc = fitz.open()\n"
        "page = doc.new_page()\n"
        "page.insert_text((50, 60), 'CITY DIAGNOSTIC LABORATORY REPORT', fontsize=15)\n"
        f"page.insert_text((50, 85), 'Report Date: {date_str}', fontsize=10)\n"
        "rows = [\n"
        f"    ('Haemoglobin', '{hb_val}', 'g/dL', '13.0 - 17.0'),\n"
        "    ('WBC Count', '7200', '/cumm', '4000 - 11000'),\n"
        "    ('Platelet Count', '128000', '/cumm', '150000 - 450000'),\n"
        "    ('Fasting Blood Sugar', '158', 'mg/dL', '70 - 100'),\n"
        "    ('Total Cholesterol', '182', 'mg/dL', '< 200'),\n"
        "]\n"
        "y = 130\n"
        "for name, val, unit, rng in rows:\n"
        "    page.insert_text((50, y), name, fontsize=11)\n"
        "    page.insert_text((240, y), val, fontsize=11)\n"
        "    page.insert_text((310, y), unit, fontsize=11)\n"
        "    page.insert_text((400, y), rng, fontsize=11)\n"
        "    y += 26\n"
        "page.insert_text((50, 285), 'Impression: Mildly reduced haemoglobin and platelets with elevated fasting glucose.', fontsize=11)\n"
        f"doc.save({repr(str(out_path))})\n"
        "doc.close()\n"
    )
    subprocess.run([str(py_exe) if py_exe.exists() else sys.executable, "-c", script], check=True)


def _make_medical_png(out_path: pathlib.Path) -> None:
    img = Image.new("RGB", (1050, 380), color=(255, 255, 255))
    d = ImageDraw.Draw(img)
    d.text((40, 50), "THYROID FUNCTION REPORT", fill=(0, 0, 0))
    d.text((40, 110), "TSH 7.40 mIU/mL HIGH 0.40 - 4.20 mIU/mL", fill=(0, 0, 0))
    d.text((40, 160), "Impression: Mild elevation of TSH.", fill=(0, 0, 0))
    img.save(str(out_path), format="PNG")


def run_e2e():
    console_errors = []
    page_errors = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1366, "height": 860})
        page = context.new_page()

        page.on("console", lambda msg: console_errors.append(msg.text) if msg.type == "error" else None)
        page.on("pageerror", lambda err: page_errors.append(str(err)))

        # 1. Create Account & Verify English UI
        test_user = f"demo_{uuid.uuid4().hex[:5]}"
        page.goto(f"{FRONTEND_URL}/login", wait_until="networkidle")
        page.get_by_role("button", name="Create Account").click()
        page.get_by_placeholder("e.g. Karthik Gowda").fill("Karthik Demo")
        page.get_by_placeholder("karthik_g").fill(test_user)
        page.get_by_placeholder("you@example.com").fill(f"{test_user}@example.com")
        page.get_by_placeholder("At least 6 characters").fill("pass1234")
        page.get_by_placeholder("Re-enter password").fill("pass1234")
        page.locator("form button[type='submit']").click()
        page.wait_for_url("**/dashboard", timeout=15000)

        # Verify NO global navbar language dropdown exists & UI is English
        page.goto(FRONTEND_URL, wait_until="networkidle")
        assert page.get_by_test_id("navbar-language-btn").count() == 0
        assert page.locator("video[src='/media/hero-bg.mp4']").count() == 1
        page.wait_for_selector("text=Understand Your", timeout=10000)

        with tempfile.TemporaryDirectory() as tmpd:
            pdf1 = pathlib.Path(tmpd) / "lab_audio_test.pdf"
            png_path = pathlib.Path(tmpd) / "thyroid_scan.png"
            _make_columnar_medical_pdf(pdf1)
            _make_medical_png(png_path)

            # 2. Upload REAL PDF -> Wait for Analysis
            page.locator("section#upload input[type='file']").first.set_input_files(str(pdf1))
            page.wait_for_selector("text=lab_audio_test.pdf", timeout=6000)
            page.locator("section#upload").get_by_role("button", name="Analyse Report").click()

            page.wait_for_selector("text=1. Report Overview", timeout=25000)
            page.wait_for_selector("text=10.6", timeout=10000)
            page.wait_for_selector("text=158", timeout=10000)

            # 3. Verify "Listen to Your Report" section has ALL 10 audio languages
            listen_sec = page.get_by_test_id("listen-to-report-section")
            listen_sec.scroll_into_view_if_needed()
            assert listen_sec.is_visible()
            all_10 = [
                ("en", "English"),
                ("kn", "Kannada"),
                ("hi", "Hindi"),
                ("te", "Telugu"),
                ("ta", "Tamil"),
                ("ml", "Malayalam"),
                ("mr", "Marathi"),
                ("bn", "Bengali"),
                ("gu", "Gujarati"),
                ("pa", "Punjabi"),
            ]
            for code, _ in all_10:
                assert page.get_by_test_id(f"audio-lang-{code}").is_visible()
            assert page.locator("[data-testid^='audio-lang-']").count() == 10

            # 4. Test all 10 languages audio generation + duration >= 50s + English UI preservation
            for code, lang_name in all_10:
                page.get_by_test_id(f"audio-lang-{code}").click()
                page.wait_for_selector(f"text=Audio Language: {lang_name}", timeout=45000)
                dur_str = page.get_by_test_id("audio-total-duration").inner_text().strip()
                mins, secs = map(int, dur_str.split(":"))
                total_secs = mins * 60 + secs
                assert total_secs >= 50, f"Expected >= 50s audio for {lang_name}, got {dur_str}"

                # Website UI & written report MUST remain in English!
                assert page.locator("header nav").get_by_role("button", name="Dashboard").is_visible()
                assert page.locator("text=1. Report Overview").is_visible()
                assert page.locator("text=Final Summary").is_visible()

            # Test Play -> Pause -> Resume -> Stop -> Replay transport controls
            page.get_by_test_id("audio-play-btn").click()
            time.sleep(0.5)
            if page.get_by_test_id("audio-pause-btn").is_visible():
                page.get_by_test_id("audio-pause-btn").click()
                page.wait_for_selector("[data-testid='audio-resume-btn']", timeout=5000)
                page.get_by_test_id("audio-resume-btn").click()
                page.get_by_test_id("audio-stop-btn").click()
                page.wait_for_selector("[data-testid='audio-play-btn']", timeout=5000)
            page.get_by_test_id("audio-replay-btn").click()
            time.sleep(0.3)

            # 5. Test Audio Generation Error + Retry UI via intercepted 502 route
            page.route(
                "**/api/report/*/audio-explanation",
                lambda route: route.fulfill(
                    status=502,
                    content_type="application/json",
                    body='{"audio_available":false,"reason":"Simulated TTS network outage"}',
                ),
            )
            page.get_by_test_id("audio-lang-kn").click()
            # Force re-request on a different speed so cache misses and triggers intercepted error
            page.locator("select[aria-label='Audio Playback Speed']").select_option("0.85")
            page.wait_for_selector("text=Simulated TTS network outage", timeout=10000)
            assert page.get_by_role("button", name="Retry Audio").is_visible()
            page.unroute("**/api/report/*/audio-explanation")
            page.get_by_role("button", name="Retry Audio").click()
            page.wait_for_selector("text=Audio Language: Kannada", timeout=35000)

            # 6. Verify Dynamic Recharts Visuals & Real Image Upload
            page.locator("section#graphics svg.recharts-surface").first.scroll_into_view_if_needed()
            assert page.locator("section#graphics svg.recharts-surface").count() >= 1

            page.goto(f"{FRONTEND_URL}/upload", wait_until="networkidle")
            page.locator("input[type='file']").first.set_input_files(str(png_path))
            page.wait_for_selector("text=thyroid_scan.png", timeout=6000)
            page.get_by_role("button", name="Analyse Report").click()
            page.wait_for_url("**/dashboard", timeout=25000)
            page.wait_for_selector("text=7.40", timeout=15000)

            # Cleanup via Recent Reports delete button on Home
            page.goto(FRONTEND_URL, wait_until="networkidle")
            while page.locator("section#recent button[title='Delete report']").count() > 0:
                page.locator("section#recent button[title='Delete report']").first.click()
                time.sleep(0.4)

        # 7. Mobile check (390x844)
        page.set_viewport_size({"width": 390, "height": 844})
        page.goto(FRONTEND_URL, wait_until="networkidle")
        time.sleep(0.4)
        overflow = page.evaluate("document.documentElement.scrollWidth > window.innerWidth + 12")
        assert not overflow, "Mobile page had unexpected horizontal overflow"

        browser.close()

    assert len(page_errors) == 0, f"Uncaught page errors: {page_errors}"
    print("PLAYWRIGHT E2E PASSED! Console errors:", len(console_errors))
    if console_errors:
        print("Console messages:", console_errors)


if __name__ == "__main__":
    run_e2e()
