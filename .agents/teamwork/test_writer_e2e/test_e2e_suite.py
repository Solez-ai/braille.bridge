"""Synthetic unit & adversarial self-tests for APICTA_Championship_Package/_e2e_tests."""

from __future__ import annotations

import io
import sys
from pathlib import Path

import docx
import pymupdf as fitz
import openpyxl
import pytest
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Inches, Pt

E2E_DIR = Path(r"c:\Projects\braile_bridge\APICTA_Championship_Package\_e2e_tests")
if str(E2E_DIR) not in sys.path:
    sys.path.insert(0, str(E2E_DIR))

import common  # noqa: E402
import run_all_e2e  # noqa: E202, E402
import verify_deck  # noqa: E402
import verify_package_and_citations  # noqa: E402
import verify_qa  # noqa: E402
import verify_script  # noqa: E402
import verify_xlsx  # noqa: E402


def _make_png_bytes(color: tuple[int, int, int] = (0, 18, 66)) -> bytes:
    buf = io.BytesIO()
    Image.new("RGB", (64, 48), color=color).save(buf, format="PNG")
    return buf.getvalue()


def _build_valid_pdf(path: Path, pages_text: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    doc = fitz.open()
    for text in pages_text:
        page = doc.new_page(width=960, height=720)
        page.insert_textbox(fitz.Rect(40, 40, 920, 680), text, fontsize=9)
    doc.save(str(path))
    doc.close()


def _build_valid_deck_set(tmp_path: Path, *, leak_partner_slide4: bool = False, extra_words_slide3: bool = False, three_sent_slide5: bool = False, omit_bb2_proto: bool = False, omit_notes_slide12: bool = False) -> tuple[Path, Path, Path, Path]:
    tmp_path.mkdir(parents=True, exist_ok=True)
    pptx_path = tmp_path / "deck.pptx"
    pdf_path = tmp_path / "deck.pdf"
    html_path = tmp_path / "deck.html"
    png_dir = tmp_path / "pngs"

    berdo_logo = Path(r"c:\Projects\braile_bridge\website\newsection\BERDO\berdo-new-logo-Z-1.png")
    berdo_bytes = berdo_logo.read_bytes() if berdo_logo.exists() else _make_png_bytes((20, 40, 60))
    crop_motor = Path(r"C:\Projects\BrailleBridge2\BrailleBridge_Everything\crop_motor.jpg")
    proto_bytes = crop_motor.read_bytes() if crop_motor.exists() else _make_png_bytes((90, 90, 90))
    render_bytes = _make_png_bytes((255, 115, 21))

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    html_sections: list[str] = []
    pdf_pages: list[str] = []

    for i in range(1, 23):
        slide = prs.slides.add_slide(blank_layout)
        role = "main" if i <= 15 else "appendix"

        # Title box
        tb_title = slide.shapes.add_textbox(Inches(0.6), Inches(0.3), Inches(10), Inches(0.8))
        tb_title.name = "slide_title"
        p_t = tb_title.text_frame.paragraphs[0]
        r_t = p_t.add_run()
        r_t.text = f"Slide {i} Title" if i <= 15 else f"Appendix A{i - 15}: Technical Backup"
        r_t.font.size = Pt(28)
        r_t.font.color.rgb = RGBColor(0x00, 0x12, 0x42)

        # Body box
        tb_body = slide.shapes.add_textbox(Inches(0.6), Inches(1.4), Inches(9), Inches(2.5))
        tb_body.name = "body_copy"
        p_b = tb_body.text_frame.paragraphs[0]
        if i == 3 and extra_words_slide3:
            body_str = " ".join(f"word{k}" for k in range(42))
        elif i == 5 and three_sent_slide5:
            body_str = "First sentence works. Second sentence explains. Third sentence breaks rule."
        elif i == 10:
            body_str = "Validated at BERDO and Dhaka University with Sightsavers support. Real readers typed live."
        elif i == 13:
            body_str = "BrailleBridge 2 Mini V0 R&D prototype uses 5 actuators for 36 passive pins at 3.6x scale."
        else:
            body_str = "BrailleBridge delivers affordable silent tactile chording for inclusive classrooms at $11.70 parts BOM."
        r_b = p_b.add_run()
        r_b.text = body_str
        r_b.font.size = Pt(16)
        r_b.font.color.rgb = RGBColor(0xFF, 0x73, 0x15) if i == 1 else RGBColor(0x00, 0x12, 0x42)

        # Tiny citation footer
        tb_foot = slide.shapes.add_textbox(Inches(0.6), Inches(6.9), Inches(11), Inches(0.4))
        tb_foot.name = "citation_footer"
        rf = tb_foot.text_frame.paragraphs[0].add_run()
        rf.text = "Source: WHO 2019; IAPB Vision Atlas 2020."
        rf.font.size = Pt(9)
        rf.font.color.rgb = RGBColor(0xFA, 0xF6, 0xF0)

        # Speaker notes on Slides 1-15
        if i <= 15 and not (omit_notes_slide12 and i == 12):
            notes = slide.notes_slide.notes_text_frame
            notes.text = f"Slide {i} speaker cue: present verified metrics clearly to APICTA judges."

        img_html = ""
        if i == 10 or (i == 4 and leak_partner_slide4):
            pic = slide.shapes.add_picture(io.BytesIO(berdo_bytes), Inches(9.8), Inches(1.5), width=Inches(2.0))
            pic.name = "berdo_partner_logo"
            img_html += '<img src="berdo-new-logo-Z-1.png" alt="BERDO partner logo" />'

        if i == 13:
            pic1 = slide.shapes.add_picture(io.BytesIO(render_bytes), Inches(7.0), Inches(1.8), width=Inches(2.5))
            pic1.name = "bb2_tablet_render"
            img_html += '<img src="bb2_tablet_render.png" alt="bb2_tablet_render" />'
            if not omit_bb2_proto:
                pic2 = slide.shapes.add_picture(io.BytesIO(proto_bytes), Inches(9.8), Inches(1.8), width=Inches(2.5))
                pic2.name = "crop_motor"
                img_html += '<img src="crop_motor.jpg" alt="crop_motor prototype" />'

        html_sections.append(
            f'<section class="slide" data-role="{role}" data-slide="{i}">'
            f'<h1 class="slide-title">Slide {i}</h1>'
            f'<p>{body_str}</p>'
            f'{img_html}'
            f'<footer class="citation">Source: WHO 2019.</footer>'
            f'</section>'
        )
        pdf_pages.append(f"Slide {i}\n{body_str}")

    prs.save(str(pptx_path))
    _build_valid_pdf(pdf_path, pdf_pages)
    html_content = (
        "<!doctype html><html><head><style>"
        "body{background:#FAF6F0;color:#001242;} .accent{color:#FF7315;}"
        "</style></head><body>"
        + "\n".join(html_sections)
        + "</body></html>"
    )
    html_path.write_text(html_content, encoding="utf-8")
    return pptx_path, pdf_path, html_path, png_dir


def _build_valid_script(tmp_path: Path, *, word_count: int = 1120, end_ts: str = "9:10", intro_fluff: bool = False, close_sentences: int = 2, stale_180ms: bool = False) -> tuple[Path, Path]:
    tmp_path.mkdir(parents=True, exist_ok=True)
    docx_path = tmp_path / "script.docx"
    pdf_path = tmp_path / "script.pdf"

    d = docx.Document()
    d.add_heading("APICTA Pitch Script & Choreography", level=1)

    hook = "My name is Samin and hello everyone today." if intro_fluff else "Close your eyes for three seconds and imagine writing an exam without reading your own words."
    d.add_paragraph(f"[0:00-0:20] {hook}")

    # Fill body words
    filler_needed = max(50, word_count - common.count_words(hook) - 35)
    chunk_words = "BrailleBridge connects tactile six-dot chording to live classroom tabs over Bluetooth and USB failover."
    chunks = []
    current = 0
    while current < filler_needed:
        chunks.append(chunk_words)
        current += common.count_words(chunk_words)
    d.add_paragraph("[0:20-4:30] " + " ".join(chunks[: len(chunks) // 2]))
    d.add_paragraph("[DEMO CUE: Launch BrailleBridge_v12.exe, pair BrailleBridge 2 and BrailleBridge 3 into separate Student Document Tabs simultaneously.]")
    if stale_180ms:
        d.add_paragraph("Our current firmware uses a 180 ms chord window.")
    d.add_paragraph(f"[4:30-{end_ts}] " + " ".join(chunks[len(chunks) // 2 :]))

    if close_sentences == 2:
        d.add_paragraph("BrailleBridge gives every blind student an independent voice today. Join us to put a keyboard on every desk across Asia-Pacific.")
    else:
        d.add_paragraph("Sentence one closes. Sentence two adds. Sentence three overflows.")

    d.add_heading("Plan A / Plan B / Plan C Fallback Matrix", level=2)
    d.add_paragraph("Plan A: Live dual BLE BrailleBridge 2 and BrailleBridge 3 into BrailleBridge_v12.exe.")
    d.add_paragraph("Plan B: Instant USB-C serial failover in Student Document Tabs.")
    d.add_paragraph("Plan C: Offline pre-recorded video and local HTML deck.")
    d.save(str(docx_path))

    paras = [p.text for p in d.paragraphs]
    mid = len(paras) // 2
    _build_valid_pdf(pdf_path, ["\n".join(paras[:mid]), "\n".join(paras[mid:])])
    return docx_path, pdf_path


def _build_valid_xlsx(tmp_path: Path, *, missing_country: bool = False, blank_cell: bool = False, omit_formulas: bool = False) -> tuple[Path, Path, Path]:
    tmp_path.mkdir(parents=True, exist_ok=True)
    xlsx_path = tmp_path / "apac.xlsx"
    docx_path = tmp_path / "apac.docx"
    pdf_path = tmp_path / "apac.pdf"

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "22_Countries"
    headers = [
        "Country",
        "Blindness_Count",
        "Population_M",
        "Braille_Script_BrailleEntry",
        "Power_JP1_J5_Adaptability",
        "NGO_Ministry_Strategy",
        "Unit_Price_USD",
        "Impact_Fund_USD",
        "Source_Citation",
    ]
    ws.append(headers)

    countries = common.APAC_22_COUNTRIES[:-1] if missing_country else common.APAC_22_COUNTRIES
    for idx, (name, _) in enumerate(countries, start=2):
        row = [
            name,
            100000 + idx * 1000,
            25.0 + idx,
            f"UEB / National Script ({name})",
            "JP1 2-3 + J5 5V USB/Li-ion",
            f"National Blind Association & Education Ministry ({name})",
            30,
            "=G{r}-15".format(r=idx) if not omit_formulas else 15,
            "IAPB Vision Atlas / WHO / UNESCO World Braille Usage",
        ]
        if blank_cell and idx == 5:
            row[4] = ""
        ws.append(row)

    total_row = len(countries) + 2
    ws.cell(total_row, 1, "TOTAL")
    ws.cell(total_row, 2, f"=SUM(B2:B{total_row-1})" if not omit_formulas else 999999)
    ws.cell(total_row, 8, f"=SUM(H2:H{total_row-1})" if not omit_formulas else 330)
    wb.save(str(xlsx_path))

    d = docx.Document()
    d.add_paragraph("22-Country Asia-Pacific Expansion Summary")
    d.add_paragraph(", ".join(c[0] for c in countries))
    d.save(str(docx_path))

    _build_valid_pdf(pdf_path, ["22-Country Asia-Pacific Expansion Summary\n" + ", ".join(c[0] for c in countries)])
    return xlsx_path, docx_path, pdf_path


def _build_valid_qa(tmp_path: Path, *, count: int = 20, punchy_two_sents: bool = False, expanded_five_sents: bool = False, invalid_slide_id: bool = False) -> tuple[Path, Path]:
    tmp_path.mkdir(parents=True, exist_ok=True)
    docx_path = tmp_path / "qa.docx"
    pdf_path = tmp_path / "qa.pdf"
    d = docx.Document()

    topics = [
        "What is new vs Orbit Writer and Perkins?",
        "How did BERDO validate BB1?",
        "What happened at Dhaka University with Sightsavers?",
        "How does multi-ESP32 Bluetooth scale without interference?",
        "How do you prevent exam cheating?",
        "How is Bangla Braille supported and verified?",
        "How does Buy-to-Give stay sustainable at $30?",
        "Is BrailleBridge 2 Mini V0 ready for blind-reader classrooms?",
        "Why Apache 2.0 open-source vs patents?",
        "How is BB1 repaired in rural schools?",
    ]

    lines_for_pdf: list[str] = []
    for i in range(1, count + 1):
        topic = topics[(i - 1) % len(topics)]
        q_line = f"Q{i}. {topic}"
        p_ans = "Punchy Answer: First sentence works. Second sentence breaks rule." if (punchy_two_sents and i == 5) else "Punchy Answer: BrailleBridge solves silent multi-student Braille typing at $11.70 parts BOM."
        if expanded_five_sents and i == 8:
            e_ans = "Expanded Answer: One. Two. Three. Four. Five."
        else:
            e_ans = "Expanded Answer: Field trials at BERDO and Dhaka University with Sightsavers confirmed silent Outemu Red chording. Multi-ESP32 BLE and USB failover keep exam labs reliable. Mini V0 remains early-stage R&D."
        slide_id = f"Appendix Slide ID: Slide 99" if (invalid_slide_id and i == 12) else f"Appendix Slide ID: A{((i - 1) % 7) + 1} (Slide {16 + ((i - 1) % 7)})"
        comp = "Judge Composure Note: Acknowledge the question calmly, cite local data, and pivot to the Appendix slide."
        for ln in (q_line, p_ans, e_ans, slide_id, comp):
            d.add_paragraph(ln)
            lines_for_pdf.append(ln)

    d.save(str(docx_path))
    _build_valid_pdf(pdf_path, ["\n".join(lines_for_pdf[:50]), "\n".join(lines_for_pdf[50:])])
    return docx_path, pdf_path


# --- Tests ---

def test_sentence_and_word_utilities():
    assert common.count_sentences("Parts cost $11.70 per unit in v4.0.") == 1
    assert common.count_sentences("Dr. Huq tested BB1 at BERDO. Students typed at 40 WPM.") == 2
    assert common.count_sentences("One. Two. Three.") == 3
    assert common.count_words("Cost is $11.70 (100+ WPM)") == 5
    assert common.match_country_name("Chinese Taipei") == "Taiwan"
    assert common.match_country_name("China (Mainland)") == "China"
    assert common.match_country_name("Lao PDR") == "Laos"
    assert common.match_country_name("Brunei Darussalam") == "Brunei"


def test_verify_deck_pass_and_adversarial_failures(tmp_path: Path):
    pptx, pdf, html, png_dir = _build_valid_deck_set(tmp_path)
    res = verify_deck.verify_deck(pptx, pdf, html, png_dir)
    assert res["ok"], res["errors"]
    assert res["pdf"]["png_count"] == 22

    # Partner logo leak on Slide 4
    d_leak = tmp_path / "leak"
    d_leak.mkdir()
    pptx, pdf, html, png_dir = _build_valid_deck_set(d_leak, leak_partner_slide4=True)
    res_leak = verify_deck.verify_deck(pptx, pdf, html, png_dir)
    assert not res_leak["ok"]
    assert any("Partner logo isolation" in e for e in res_leak["errors"])

    # >35 body words on Slide 3
    d_words = tmp_path / "words"
    d_words.mkdir()
    pptx, pdf, html, png_dir = _build_valid_deck_set(d_words, extra_words_slide3=True)
    res_words = verify_deck.verify_deck(pptx, pdf, html, png_dir)
    assert not res_words["ok"]
    assert any("exceed 35 body words" in e for e in res_words["errors"])

    # >2 sentence paragraph on Slide 5
    d_sent = tmp_path / "sent"
    d_sent.mkdir()
    pptx, pdf, html, png_dir = _build_valid_deck_set(d_sent, three_sent_slide5=True)
    res_sent = verify_deck.verify_deck(pptx, pdf, html, png_dir)
    assert not res_sent["ok"]
    assert any(">2-sentence paragraphs" in e for e in res_sent["errors"])

    # Missing BB2 prototype photo on Slide 13
    d_bb2 = tmp_path / "bb2"
    d_bb2.mkdir()
    pptx, pdf, html, png_dir = _build_valid_deck_set(d_bb2, omit_bb2_proto=True)
    res_bb2 = verify_deck.verify_deck(pptx, pdf, html, png_dir)
    assert not res_bb2["ok"]
    assert any("prototype photo" in e for e in res_bb2["errors"])

    # Missing speaker notes on Slide 12
    d_notes = tmp_path / "notes"
    d_notes.mkdir()
    pptx, pdf, html, png_dir = _build_valid_deck_set(d_notes, omit_notes_slide12=True)
    res_notes = verify_deck.verify_deck(pptx, pdf, html, png_dir)
    assert not res_notes["ok"]
    assert any("speaker notes" in e for e in res_notes["errors"])


def test_verify_script_pass_and_adversarial_failures(tmp_path: Path):
    dx, pd = _build_valid_script(tmp_path)
    res = verify_script.verify_script(dx, pd)
    assert res["ok"], res["errors"]

    d_fluff = tmp_path / "fluff"
    d_fluff.mkdir()
    dx, pd = _build_valid_script(d_fluff, intro_fluff=True)
    assert not verify_script.verify_script(dx, pd)["ok"]

    d_short = tmp_path / "short"
    d_short.mkdir()
    dx, pd = _build_valid_script(d_short, word_count=750)
    assert not verify_script.verify_script(dx, pd)["ok"]

    d_late = tmp_path / "late"
    d_late.mkdir()
    dx, pd = _build_valid_script(d_late, end_ts="9:45")
    assert not verify_script.verify_script(dx, pd)["ok"]

    d_close = tmp_path / "close"
    d_close.mkdir()
    dx, pd = _build_valid_script(d_close, close_sentences=3)
    assert not verify_script.verify_script(dx, pd)["ok"]


def test_verify_xlsx_pass_and_adversarial_failures(tmp_path: Path):
    x, dx, pd = _build_valid_xlsx(tmp_path)
    res = verify_xlsx.verify_xlsx(x, dx, pd)
    assert res["ok"], res["errors"]

    d_miss = tmp_path / "miss"
    d_miss.mkdir()
    x, dx, pd = _build_valid_xlsx(d_miss, missing_country=True)
    assert not verify_xlsx.verify_xlsx(x, dx, pd)["ok"]

    d_blank = tmp_path / "blank"
    d_blank.mkdir()
    x, dx, pd = _build_valid_xlsx(d_blank, blank_cell=True)
    assert not verify_xlsx.verify_xlsx(x, dx, pd)["ok"]

    d_noform = tmp_path / "noform"
    d_noform.mkdir()
    x, dx, pd = _build_valid_xlsx(d_noform, omit_formulas=True)
    assert not verify_xlsx.verify_xlsx(x, dx, pd)["ok"]


def test_verify_qa_pass_and_adversarial_failures(tmp_path: Path):
    dx, pd = _build_valid_qa(tmp_path)
    res = verify_qa.verify_qa(dx, pd)
    assert res["ok"], res["errors"]

    d19 = tmp_path / "q19"
    d19.mkdir()
    dx, pd = _build_valid_qa(d19, count=19)
    assert not verify_qa.verify_qa(dx, pd)["ok"]

    dp2 = tmp_path / "qp2"
    dp2.mkdir()
    dx, pd = _build_valid_qa(dp2, punchy_two_sents=True)
    assert not verify_qa.verify_qa(dx, pd)["ok"]

    de5 = tmp_path / "qe5"
    de5.mkdir()
    dx, pd = _build_valid_qa(de5, expanded_five_sents=True)
    assert not verify_qa.verify_qa(dx, pd)["ok"]

    dbad = tmp_path / "qbad"
    dbad.mkdir()
    dx, pd = _build_valid_qa(dbad, invalid_slide_id=True)
    assert not verify_qa.verify_qa(dx, pd)["ok"]


def test_run_all_e2e_and_stale_citation_scan(tmp_path: Path):
    pkg = tmp_path / "pkg"
    dl = tmp_path / "dl"
    for rel in common.EXPECTED_DELIVERABLES:
        (pkg / rel).parent.mkdir(parents=True, exist_ok=True)
        (dl / rel).parent.mkdir(parents=True, exist_ok=True)

    pptx, pdf, html, png_dir = _build_valid_deck_set(tmp_path / "gen_deck")
    (pkg / "01_Presentation_Deck/BrailleBridge_APICTA_Deck.pptx").write_bytes(pptx.read_bytes())
    (pkg / "01_Presentation_Deck/BrailleBridge_APICTA_Deck.pdf").write_bytes(pdf.read_bytes())
    (pkg / "01_Presentation_Deck/BrailleBridge_APICTA_Deck.html").write_bytes(html.read_bytes())

    sdx, spd = _build_valid_script(tmp_path / "gen_script")
    (pkg / "02_Pitch_Script_and_Demo/BrailleBridge_APICTA_Pitch_Script_and_Demo.docx").write_bytes(sdx.read_bytes())
    (pkg / "02_Pitch_Script_and_Demo/BrailleBridge_APICTA_Pitch_Script_and_Demo.pdf").write_bytes(spd.read_bytes())

    xx, xdx, xpd = _build_valid_xlsx(tmp_path / "gen_xlsx")
    (pkg / "03_AsiaPacific_Expansion/BrailleBridge_22_Country_AsiaPacific_Expansion.xlsx").write_bytes(xx.read_bytes())
    (pkg / "03_AsiaPacific_Expansion/BrailleBridge_22_Country_AsiaPacific_Expansion.docx").write_bytes(xdx.read_bytes())
    (pkg / "03_AsiaPacific_Expansion/BrailleBridge_22_Country_AsiaPacific_Expansion.pdf").write_bytes(xpd.read_bytes())

    qdx, qpd = _build_valid_qa(tmp_path / "gen_qa")
    (pkg / "04_Judge_QA_CheatSheet/BrailleBridge_Top20_APICTA_Judge_QA.docx").write_bytes(qdx.read_bytes())
    (pkg / "04_Judge_QA_CheatSheet/BrailleBridge_Top20_APICTA_Judge_QA.pdf").write_bytes(qpd.read_bytes())

    for rel in common.EXPECTED_DELIVERABLES:
        (dl / rel).write_bytes((pkg / rel).read_bytes())

    full_res = run_all_e2e.run_all(pkg, dl, png_dir)
    assert full_res["overall_ok"], full_res

    # Inject stale 180 ms error & test detection
    bad_sdx, bad_spd = _build_valid_script(tmp_path / "gen_bad_script", stale_180ms=True)
    (pkg / "02_Pitch_Script_and_Demo/BrailleBridge_APICTA_Pitch_Script_and_Demo.docx").write_bytes(bad_sdx.read_bytes())
    (dl / "02_Pitch_Script_and_Demo/BrailleBridge_APICTA_Pitch_Script_and_Demo.docx").write_bytes(bad_sdx.read_bytes())
    bad_pkg_res = verify_package_and_citations.verify_package_and_citations(pkg, dl)
    assert not bad_pkg_res["ok"]
    assert any("180 ms" in e for e in bad_pkg_res["errors"])

    # Contextualized legacy 180 ms should pass text scan
    assert verify_package_and_citations._scan_text_for_errors(
        "test.docx", "Decode-on-release replaced the retired legacy 180 ms chord window."
    ) == []
    assert verify_package_and_citations._scan_text_for_errors("test.docx", "30 units cost $44,850.") != []
    assert verify_package_and_citations._scan_text_for_errors("test.docx", "Connect VIN to J4.19.") != []
