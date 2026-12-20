import csv
import html
import io
import re
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, List

import pymupdf
from backend.app.config import Config
from backend.app.utils.privacy import EDUCATIONAL_DISCLAIMER


def _build_font_archive_and_css():
    dirs = [str(Config.FONTS_DIR)]
    win_fonts = Path(r"C:\Windows\Fonts")
    if win_fonts.exists():
        dirs.append(str(win_fonts))
    archive = pymupdf.Archive(dirs)

    rules = []
    font_map = {
        "AMRSBody": "Inter-Regular.ttf",
        "AMRSKannada": "NotoSansKannada-Regular.ttf",
        "AMRSDevanagari": "NotoSansDevanagari-Regular.ttf",
        "NirmalaFallback": "Nirmala.ttc",
    }
    for family, fname in font_map.items():
        if (Config.FONTS_DIR / fname).exists() or (win_fonts / fname).exists():
            rules.append(f"@font-face {{ font-family: '{family}'; src: url('{fname}'); }}")
    return archive, "\n".join(rules)


def generate_pdf_report(
    report_meta: Dict[str, Any],
    summary: Dict[str, Any],
    lab_results: List[Dict[str, Any]],
    term_explanations: List[Dict[str, Any]],
    lang: str,
    out_path: Path,
    comprehensive: Dict[str, Any] = None,
) -> Path:
    """
    Generate an educational PDF report in English, Kannada, or Hindi
    using PyMuPDF Story (MuPDF + HarfBuzz Indic script shaping).
    """
    out_path.parent.mkdir(parents=True, exist_ok=True)
    archive, font_css = _build_font_archive_and_css()

    lang_labels = {
        "en": "English",
        "kn": "ಕನ್ನಡ (Kannada)",
        "hi": "हिन्दी (Hindi)",
        "ta": "தமிழ் (Tamil)",
        "te": "తెలుగు (Telugu)",
        "ml": "മലയാളം (Malayalam)",
        "mr": "मराठी (Marathi)",
        "bn": "বাংলা (Bengali)",
        "gu": "ગુજરાતી (Gujarati)",
        "pa": "ਪੰਜਾਬੀ (Punjabi)",
        "ur": "اردو (Urdu)",
        "es": "Español (Spanish)",
    }
    lang_label = lang_labels.get(lang, lang.upper())
    dir_attr = "rtl" if lang == "ur" else "ltr"

    headers_i18n = {
        "en": {
            "subtitle": "Complex Reports. Simple Understanding.",
            "file": "Original File",
            "rdate": "Report Date",
            "adate": "Analysis Date",
            "lang": "Language",
            "overview": "Simplified Overview",
            "tests": "Extracted Medical Test Results",
            "col_test": "Test Name",
            "col_val": "Result",
            "col_unit": "Unit",
            "col_ref": "Printed Range",
            "col_flag": "Status",
            "col_page": "Page",
            "findings": "Simplified Key Findings & Conclusion",
            "terms": "Medical Terminology Explained",
            "questions": "Questions to Discuss With Your Clinician",
            "disclaimer_title": "Educational Use Disclaimer",
        },
        "kn": {
            "subtitle": "ಸಂಕೀರ್ಣ ವರದಿಗಳು. ಸರಳ ತಿಳುವಳಿಕೆ.",
            "file": "ಮೂಲ ಕಡತ",
            "rdate": "ವರದಿ ದಿನಾಂಕ",
            "adate": "ವಿಶ್ಲೇಷಣೆ ದಿನಾಂಕ",
            "lang": "ಭಾಷೆ",
            "overview": "ಸರಳೀಕೃತ ಸಾರಾಂಶ",
            "tests": "ಗುರುತಿಸಿದ ವೈದ್ಯಕೀಯ ಪರೀಕ್ಷಾ ಫಲಿತಾಂಶಗಳು",
            "col_test": "ಪರೀಕ್ಷೆ",
            "col_val": "ಫಲಿತಾಂಶ",
            "col_unit": "ಘಟಕ",
            "col_ref": "ಮುದ್ರಿತ ವ್ಯಾಪ್ತಿ",
            "col_flag": "ಸ್ಥಿತಿ",
            "col_page": "ಪುಟ",
            "findings": "ಪ್ರಮುಖ ಅಂಶಗಳು ಮತ್ತು ತೀರ್ಮಾನ",
            "terms": "ವೈದ್ಯಕೀಯ ಪದಗಳ ವಿವರಣೆ",
            "questions": "ವೈದ್ಯರೊಂದಿಗೆ ಚರ್ಚಿಸಲು ಪ್ರಶ್ನೆಗಳು",
            "disclaimer_title": "ಶೈಕ್ಷಣಿಕ ಬಳಕೆಯ ಸೂಚನೆ",
        },
        "hi": {
            "subtitle": "जटिल रिपोर्ट। सरल समझ।",
            "file": "मूल फ़ाइल",
            "rdate": "रिपोर्ट तिथि",
            "adate": "विश्लेषण तिथि",
            "lang": "भाषा",
            "overview": "सरलीकृत सारांश",
            "tests": "निकाले गए चिकित्सा परीक्षण परिणाम",
            "col_test": "परीक्षण",
            "col_val": "परिणाम",
            "col_unit": "इकाई",
            "col_ref": "मुद्रित सीमा",
            "col_flag": "स्थिति",
            "col_page": "पृष्ठ",
            "findings": "प्रमुख निष्कर्ष और सारांश",
            "terms": "चिकित्सीय शब्दों का सरल अर्थ",
            "questions": "अपने डॉक्टर से पूछने के लिए प्रश्न",
            "disclaimer_title": "शैक्षिक उपयोग अस्वीकरण",
        },
    }
    h = headers_i18n.get(lang, headers_i18n["en"])

    status_badge_styles = {
        "GREEN": ("#DCFCE7", "#166534", "Within Range"),
        "AMBER": ("#FEF3C7", "#92400E", "Outside Range"),
        "RED": ("#FEE2E2", "#991B1B", "Critical"),
        "GREY": ("#F1F5F9", "#334155", "Review"),
        "BLUE": ("#DBEAFE", "#1E40AF", "Info"),
    }

    rows_html = []
    for r in lab_results:
        bg, fg, lbl = status_badge_styles.get(r["status_label"], ("#F1F5F9", "#334155", r["status_label"]))
        if r.get("direction") == "above" and r["status_label"] == "AMBER":
            lbl = "Above Range"
        elif r.get("direction") == "below" and r["status_label"] == "AMBER":
            lbl = "Below Range"
        rows_html.append(
            f"""
            <tr>
              <td>{html.escape(str(r.get('test_name', '')))}</td>
              <td><b>{html.escape(str(r.get('value_raw', '')))}</b></td>
              <td>{html.escape(str(r.get('unit') or '-'))}</td>
              <td>{html.escape(str(r.get('ref_range_raw') or 'Unavailable'))}</td>
              <td><span style="background:{bg};color:{fg};padding:2px 6px;border-radius:4px;font-size:8.5pt;">{html.escape(lbl)}</span></td>
              <td style="text-align:center;">p.{r.get('page_number', 1)}</td>
            </tr>
            """
        )

    findings_html = "".join(f"<li>{html.escape(str(item))}</li>" for item in summary.get("key_findings", []))
    terms_source = summary.get("localized_terms") or term_explanations
    terms_html = "".join(
        f"<li><b>{html.escape(str(t.get('term', '')))}</b> (p.{t.get('page_number', 1)}): "
        f"{html.escape(str(t.get('simple_meaning', '')))}</li>"
        for t in terms_source[:25]
    )
    questions_html = "".join(
        f"<li>{html.escape(str(q))}</li>" for q in summary.get("questions_for_doctor", [])
    )

    comp_html = ""
    if comprehensive:
        stats_cols = comprehensive.get("statistical_analysis", {}).get("numeric_columns", [])
        stats_table = ""
        if stats_cols:
            s_rows = "".join(
                f"<tr><td>{html.escape(str(s.get('source','')))}</td><td><b>{html.escape(str(s.get('column','')))}</b></td>"
                f"<td>{s.get('sum')}</td><td>{s.get('mean')}</td><td>{s.get('min')} – {s.get('max')}</td><td>{s.get('count')}</td></tr>"
                for s in stats_cols[:25]
            )
            stats_table = (
                "<h2>Statistical Analysis</h2>"
                "<table class='results'><thead><tr><th>Source</th><th>Column</th><th>Total</th><th>Average</th><th>Range</th><th>Count</th></tr></thead>"
                f"<tbody>{s_rows}</tbody></table>"
            )
        insights_li = "".join(f"<li>{html.escape(str(x))}</li>" for x in comprehensive.get("important_insights", []))
        anoms_li = "".join(
            f"<li>{html.escape(str(x))}</li>"
            for x in (comprehensive.get("inconsistencies_and_anomalies", []) + comprehensive.get("missing_info_and_gaps", []))[:10]
        )
        comp_html = (
            f"<h2>Detailed Content Explanation</h2><p>{html.escape(str(comprehensive.get('detailed_content_explanation','')))}</p>"
            + stats_table
            + (f"<h2>Important Insights</h2><ul>{insights_li}</ul>" if insights_li else "")
            + (f"<h2>Anomalies, Inconsistencies & Data Gaps</h2><ul>{anoms_li}</ul>" if anoms_li else "")
        )

    analysis_date = datetime.now().strftime("%Y-%m-%d %H:%M")
    html_content = f"""
    <html dir="{dir_attr}">
    <head>
      <style>
        {font_css}
        body {{
          font-family: 'AMRSBody', 'NirmalaFallback', 'AMRSKannada', 'AMRSDevanagari', sans-serif;
          font-size: 10pt;
          color: #102A43;
          line-height: 1.45;
        }}
        .header {{
          background-color: #031525;
          color: #F5FAFF;
          padding: 14px 18px;
          border-radius: 6px;
          margin-bottom: 12px;
        }}
        .brand {{ font-size: 16pt; font-weight: bold; color: #00D9FF; }}
        .sub {{ font-size: 9.5pt; color: #CBD5E1; margin-top: 2px; }}
        .meta {{
          width: 100%;
          border-collapse: collapse;
          margin-bottom: 12px;
          font-size: 9pt;
          background: #F4F8FC;
        }}
        .meta td {{ padding: 6px 8px; border: 1px solid #CBD5E1; }}
        h2 {{
          font-size: 12pt;
          color: #0066FF;
          border-bottom: 1.5px solid #BFDBFE;
          padding-bottom: 3px;
          margin-top: 14px;
          margin-bottom: 6px;
        }}
        table.results {{
          width: 100%;
          border-collapse: collapse;
          font-size: 9pt;
          margin-top: 6px;
        }}
        table.results th {{
          background: #E2E8F0;
          color: #102A43;
          text-align: left;
          padding: 6px;
          border: 1px solid #CBD5E1;
        }}
        table.results td {{
          padding: 5px 6px;
          border: 1px solid #E2E8F0;
        }}
        ul {{ margin: 4px 0 8px 18px; padding: 0; }}
        li {{ margin-bottom: 4px; }}
        .disclaimer {{
          margin-top: 14px;
          padding: 10px 12px;
          background: #EFF6FF;
          border-left: 4px solid #0066FF;
          font-size: 9pt;
          color: #1E3A8A;
        }}
      </style>
    </head>
    <body>
      <div class="header">
        <div class="brand">AMRS — AI Medical Report Simplifier</div>
        <div class="sub">{html.escape(h['subtitle'])}</div>
      </div>

      <table class="meta">
        <tr>
          <td><b>{html.escape(h['file'])}:</b> {html.escape(str(report_meta.get('display_name', '')))}</td>
          <td><b>{html.escape(h['rdate'])}:</b> {html.escape(str(report_meta.get('report_date') or 'Not specified'))}</td>
        </tr>
        <tr>
          <td><b>{html.escape(h['adate'])}:</b> {analysis_date}</td>
          <td><b>{html.escape(h['lang'])}:</b> {html.escape(lang_label)}</td>
        </tr>
      </table>

      <h2>{html.escape(h['overview'])}</h2>
      <p>{html.escape(str(summary.get('overview', '')))}</p>

      {"<h2>" + html.escape(h['tests']) + "</h2><table class='results'><thead><tr><th>" + html.escape(h['col_test']) + "</th><th>" + html.escape(h['col_val']) + "</th><th>" + html.escape(h['col_unit']) + "</th><th>" + html.escape(h['col_ref']) + "</th><th>" + html.escape(h['col_flag']) + "</th><th>" + html.escape(h['col_page']) + "</th></tr></thead><tbody>" + "".join(rows_html) + "</tbody></table>" if rows_html else ""}

      <h2>{html.escape(h['findings'])}</h2>
      <p>{html.escape(str(summary.get('conclusion_explanation', '')))}</p>
      {"<ul>" + findings_html + "</ul>" if findings_html else ""}

      {"<h2>" + html.escape(h['terms']) + "</h2><ul>" + terms_html + "</ul>" if terms_html else ""}

      {comp_html}

      <h2>{html.escape(h['questions'])}</h2>
      <ul>{questions_html}</ul>

      <div class="disclaimer">
        <b>{html.escape(h['disclaimer_title'])}:</b>
        {html.escape(str(summary.get('disclaimer') or EDUCATIONAL_DISCLAIMER))}
      </div>
    </body>
    </html>
    """

    story = pymupdf.Story(html=html_content, archive=archive)
    writer = pymupdf.DocumentWriter(str(out_path))
    mediabox = pymupdf.paper_rect("a4")
    where = mediabox + (36, 36, -36, -36)
    more = True
    while more:
        device = writer.begin_page(mediabox)
        more, _ = story.place(where)
        story.draw(device, None)
        writer.end_page()
    writer.close()
    return out_path


def generate_csv_report(lab_results: List[Dict[str, Any]], comprehensive: Dict[str, Any] = None) -> str:
    buf = io.StringIO()
    writer = csv.writer(buf)
    if lab_results:
        writer.writerow(
            [
                "Test Name",
                "Normalized Term",
                "Category",
                "Value",
                "Unit",
                "Printed Reference Range",
                "Lab Flag",
                "AMRS Classification",
                "Direction",
                "Source Page",
                "Needs Verification",
            ]
        )
        for r in lab_results:
            writer.writerow(
                [
                    r.get("test_name", ""),
                    r.get("normalized_name", ""),
                    r.get("category", ""),
                    r.get("value_raw", ""),
                    r.get("unit") or "",
                    r.get("ref_range_raw") or "",
                    r.get("lab_flag") or "",
                    r.get("status_label", ""),
                    r.get("direction") or "",
                    r.get("page_number", 1),
                    "Yes" if r.get("needs_verification") else "No",
                ]
            )
    elif comprehensive and comprehensive.get("tables_analysis"):
        tbl = comprehensive["tables_analysis"][0]
        writer.writerow(tbl.get("columns", []))
        for row in tbl.get("rows", []):
            writer.writerow(row)
    else:
        writer.writerow(["Section", "Summary"])
        if comprehensive:
            writer.writerow(["Executive Summary", comprehensive.get("executive_summary", "")])
            for f in comprehensive.get("key_findings", []):
                writer.writerow(["Key Finding", f])
            writer.writerow(["Final Conclusion", comprehensive.get("final_conclusion", "")])
    return buf.getvalue()


def generate_xlsx_report(
    report_meta: Dict[str, Any],
    lab_results: List[Dict[str, Any]],
    comprehensive: Dict[str, Any],
    out_path: Path,
) -> Path:
    import openpyxl

    out_path.parent.mkdir(parents=True, exist_ok=True)
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Executive Summary"
    ws.append(["Field", "Value"])
    ws.append(["Filename", report_meta.get("display_name", "")])
    ws.append(["Category", report_meta.get("report_category", "")])
    ws.append(["Analysis Mode", comprehensive.get("ai_provider_label", "")])
    ws.append(["Executive Summary", comprehensive.get("executive_summary", "")])
    ws.append(["Detailed Explanation", comprehensive.get("detailed_content_explanation", "")])
    ws.append(["Final Conclusion", comprehensive.get("final_conclusion", "")])

    for f in comprehensive.get("key_findings", []):
        ws.append(["Key Finding", str(f)])
    for r in comprehensive.get("recommendations", []):
        ws.append(["Recommendation", str(r)])

    stats = comprehensive.get("statistical_analysis", {}).get("numeric_columns", [])
    if stats:
        ws_stats = wb.create_sheet("Statistical Analysis")
        ws_stats.append(["Source", "Column", "Count", "Total", "Average", "Median", "Min", "Max", "Std Dev", "Trend"])
        for s in stats:
            ws_stats.append([
                s.get("source", ""), s.get("column", ""), s.get("count", 0),
                s.get("sum", 0), s.get("mean", 0), s.get("median", 0),
                s.get("min", 0), s.get("max", 0), s.get("std_dev", 0), s.get("trend", ""),
            ])

    if lab_results:
        ws_lab = wb.create_sheet("Test Results")
        ws_lab.append(["Test Name", "Value", "Unit", "Reference Range", "Status", "Page"])
        for r in lab_results:
            ws_lab.append([
                r.get("test_name", ""), r.get("value_raw", ""), r.get("unit") or "",
                r.get("ref_range_raw") or "", r.get("status_label", ""), r.get("page_number", 1),
            ])

    for idx, tbl in enumerate(comprehensive.get("tables_analysis", [])[:5]):
        title = re.sub(r"[\[\]:*?/\\]", "_", tbl.get("title", f"Table_{idx+1}"))[:28]
        ws_t = wb.create_sheet(title or f"Table_{idx+1}")
        if tbl.get("columns"):
            ws_t.append(tbl["columns"])
        for row in tbl.get("rows", []):
            ws_t.append(row)

    wb.save(str(out_path))
    return out_path
