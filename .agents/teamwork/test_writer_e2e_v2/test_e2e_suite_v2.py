"""Synthetic unit & adversarial self-tests (v2) for APICTA_Championship_Package/_e2e_tests."""

from __future__ import annotations

import base64
import io
import sys
from pathlib import Path

import docx
import pymupdf as fitz
import openpyxl
import pytest
from PIL import Image, ImageDraw
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Inches, Pt

E2E_DIR = Path(r"c:\Projects\braile_bridge\APICTA_Championship_Package\_e2e_tests")
if str(E2E_DIR) not in sys.path:
    sys.path.insert(0, str(E2E_DIR))

import common  # noqa: E402
import run_all_e2e  # noqa: E402
import verify_deck  # noqa: E402
import verify_package_and_citations  # noqa: E402
import verify_qa  # noqa: E402
import verify_script  # noqa: E402
import verify_xlsx  # noqa: E402


def _make_transparent_png_bytes(
    fg_color: tuple[int, int, int, int] = (0, 18, 66, 255),
    size: tuple[int, int] = (80, 60),
) -> bytes:
    """Create a genuine transparent-background RGBA PNG (>50% transparent area)."""
    im = Image.new("RGBA", size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(im)
    w, h = size
    draw.rectangle((w // 4, h // 4, (3 * w) // 4, (3 * h) // 4), fill=fg_color)
    buf = io.BytesIO()
    im.save(buf, format="PNG")
    return buf.getvalue()


def _make_opaque_png_bytes(
    color: tuple[int, int, int] = (0, 18, 66),
    mode: str = "RGB",
    size: tuple[int, int] = (80, 60),
) -> bytes:
    buf = io.BytesIO()
    if mode == "RGBA":
        Image.new("RGBA", size, color=(*color, 255)).save(buf, format="PNG")
    else:
        Image.new("RGB", size, color=color).save(buf, format="PNG")
    return buf.getvalue()


def _make_jpeg_bytes(color: tuple[int, int, int] = (120, 120, 120), size: tuple[int, int] = (80, 60)) -> bytes:
    buf = io.BytesIO()
    Image.new("RGB", size, color=color).save(buf, format="JPEG")
    return buf.getvalue()


def _to_data_uri_png(blob: bytes, mime: str = "image/png") -> str:
    return f"data:{mime};base64,{base64.b64encode(blob).decode('ascii')}"


def _build_valid_pdf(path: Path, pages_text: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    doc = fitz.open()
    for text in pages_text:
        page = doc.new_page(width=960, height=720)
        page.insert_textbox(fitz.Rect(40, 40, 920, 680), text, fontsize=9)
    doc.save(str(path))
    doc.close()


def _build_valid_deck_set(
    tmp_path: Path,
    *,
    canvas_hex: str = "FFFFFF",
    leak_partner_slide4: bool = False,
    extra_words_slide3: bool = False,
    three_sent_slide5: bool = False,
    omit_bb2_render: bool = False,
    omit_bb2_stage_label: bool = False,
    omit_bb_logo: bool = False,
    omit_notes_slide12: bool = False,
    inject_opaque_rgb_pptx: bool = False,
    inject_opaque_rgba_pptx: bool = False,
    inject_jpeg_pptx: bool = False,
    inject_opaque_html: bool = False,
    inject_irl_berdo_pptx: bool = False,
    inject_irl_du_html: bool = False,
    inject_motor_pptx: bool = False,
    inject_servo_html: bool = False,
) -> tuple[Path, Path, Path, Path]:
    tmp_path.mkdir(parents=True, exist_ok=True)
    pptx_path = tmp_path / "deck.pptx"
    pdf_path = tmp_path / "deck.pdf"
    html_path = tmp_path / "deck.html"
    png_dir = tmp_path / "pngs"

    bb_logo_src = Path(r"c:\Projects\braile_bridge\APICTA_Championship_Package\_build\assets\logos\logo-wordmark.png")
    bb_logo_bytes = (
        bb_logo_src.read_bytes()
        if bb_logo_src.exists()
        else _make_transparent_png_bytes((0, 18, 66, 255))
    )

    berdo_logo = Path(r"c:\Projects\braile_bridge\website\newsection\BERDO\berdo-new-logo-Z-1.png")
    berdo_bytes = (
        berdo_logo.read_bytes()
        if berdo_logo.exists()
        else _make_transparent_png_bytes((20, 40, 60, 255))
    )
    render_bytes = _make_transparent_png_bytes((255, 115, 21, 255))

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    html_sections: list[str] = []
    pdf_pages: list[str] = []

    canvas_rgb = RGBColor(0xFF, 0xFF, 0xFF) if canvas_hex.upper() == "FFFFFF" else RGBColor(0xFA, 0xF6, 0xF0)

    for i in range(1, 23):
        slide = prs.slides.add_slide(blank_layout)
        role = "main" if i <= 15 else "appendix"

        # Plain solid canvas background (no decorative shapes/cards!)
        bg_fill = slide.background.fill
        bg_fill.solid()
        bg_fill.fore_color.rgb = canvas_rgb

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
            if omit_bb2_stage_label:
                body_str = "BrailleBridge 2 uses 5 actuators for 36 passive pins."
            else:
                body_str = "BrailleBridge 2 Mini V0 Early R&D prototype uses 5 actuators for 36 passive pins at 3.6x scale."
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
        rf.font.color.rgb = RGBColor(0x00, 0x12, 0x42)

        # Speaker notes on Slides 1-15
        if i <= 15 and not (omit_notes_slide12 and i == 12):
            notes = slide.notes_slide.notes_text_frame
            notes.text = f"Slide {i} speaker cue: present verified metrics clearly to APICTA judges."

        img_html = ""
        if i == 1 and not omit_bb_logo:
            pic_logo = slide.shapes.add_picture(io.BytesIO(bb_logo_bytes), Inches(10.5), Inches(0.3), width=Inches(2.2))
            pic_logo.name = "logo-wordmark"
            img_html += f'<img src="{_to_data_uri_png(bb_logo_bytes)}" alt="BrailleBridge logo-wordmark" />'

        if i == 10 or (i == 4 and leak_partner_slide4):
            pic = slide.shapes.add_picture(io.BytesIO(berdo_bytes), Inches(9.8), Inches(1.5), width=Inches(2.0))
            pic.name = "berdo_partner_logo"
            img_html += f'<img src="{_to_data_uri_png(berdo_bytes)}" alt="BERDO partner logo" />'

        if i == 13 and not omit_bb2_render:
            pic1 = slide.shapes.add_picture(io.BytesIO(render_bytes), Inches(7.0), Inches(1.8), width=Inches(2.8))
            pic1.name = "bb2_tablet_hero"
            img_html += f'<img src="{_to_data_uri_png(render_bytes)}" alt="bb2_tablet_hero render" />'

        # Adversarial injections
        if i == 4 and inject_opaque_rgb_pptx:
            bad_pic = slide.shapes.add_picture(io.BytesIO(_make_opaque_png_bytes()), Inches(6.5), Inches(3.8), width=Inches(2.0))
            bad_pic.name = "opaque_rgb_chart"
        if i == 4 and inject_opaque_rgba_pptx:
            bad_pic = slide.shapes.add_picture(io.BytesIO(_make_opaque_png_bytes(mode="RGBA")), Inches(6.5), Inches(3.8), width=Inches(2.0))
            bad_pic.name = "opaque_rgba_chart"
        if i == 4 and inject_jpeg_pptx:
            bad_pic = slide.shapes.add_picture(io.BytesIO(_make_jpeg_bytes()), Inches(6.5), Inches(3.8), width=Inches(2.0))
            bad_pic.name = "opaque_jpeg_photo"
        if i == 4 and inject_opaque_html:
            img_html += f'<img src="{_to_data_uri_png(_make_opaque_png_bytes())}" alt="opaque_chart" />'

        if i == 10 and inject_irl_berdo_pptx:
            irl_src = Path(r"c:\Projects\braile_bridge\APICTA_Championship_Package\_build\assets\field\berdo_saidul_huq_testing.jpg")
            irl_bytes = irl_src.read_bytes() if irl_src.exists() else _make_transparent_png_bytes()
            irl_pic = slide.shapes.add_picture(io.BytesIO(irl_bytes), Inches(7.0), Inches(3.8), width=Inches(2.0))
            irl_pic.name = "berdo_saidul_huq_testing"
        if i == 10 and inject_irl_du_html:
            img_html += f'<img src="{_to_data_uri_png(_make_transparent_png_bytes())}" alt="du-photo-1-plaque" />'

        if i == 13 and inject_motor_pptx:
            motor_src = Path(r"C:\Projects\BrailleBridge2\BrailleBridge_Everything\crop_motor.jpg")
            motor_bytes = motor_src.read_bytes() if motor_src.exists() else _make_transparent_png_bytes()
            m_pic = slide.shapes.add_picture(io.BytesIO(motor_bytes), Inches(9.8), Inches(1.8), width=Inches(2.2))
            m_pic.name = "crop_motor"
        if i == 13 and inject_servo_html:
            img_html += f'<img src="{_to_data_uri_png(_make_transparent_png_bytes())}" alt="proto_servo_tilted_clean" />'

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
        f"body{{background:#{canvas_hex};color:#001242;}} .accent{{color:#FF7315;}}"
        "</style></head><body>"
        + "\n".join(html_sections)
        + "</body></html>"
    )
    html_path.write_text(html_content, encoding="utf-8")
    return pptx_path, pdf_path, html_path, png_dir


def _build_valid_script(tmp_path: Path, *, word_count: int = 1120, end_ts: str = "9:10", stale_180ms: bool = False) -> tuple[Path, Path]:
    tmp_path.mkdir(parents=True, exist_ok=True)
    docx_path = tmp_path / "script.docx"
    pdf_path = tmp_path / "script.pdf"

    d = docx.Document()
    d.add_heading("APICTA Pitch Script & Choreography", level=1)

    hook = "Close your eyes for three seconds and imagine writing an exam without reading your own words."
    d.add_paragraph(f"[0:00-0:20] {hook}")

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
    d.add_paragraph("BrailleBridge gives every blind student an independent voice today. Join us to put a keyboard on every desk across Asia-Pacific.")

    d.add_heading("Plan A / Plan B / Plan C Fallback Matrix", level=2)
    d.add_paragraph("Plan A: Live dual BLE BrailleBridge 2 and BrailleBridge 3 into BrailleBridge_v12.exe.")
    d.add_paragraph("Plan B: Instant USB-C serial failover in Student Document Tabs.")
    d.add_paragraph("Plan C: Offline pre-recorded video and local HTML deck.")
    d.save(str(docx_path))

    paras = [p.text for p in d.paragraphs]
    mid = len(paras) // 2
    _build_valid_pdf(pdf_path, ["\n".join(paras[:mid]), "\n".join(paras[mid:])])
    return docx_path, pdf_path


def _build_valid_xlsx(tmp_path: Path) -> tuple[Path, Path, Path]:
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

    for idx, (name, _) in enumerate(common.APAC_22_COUNTRIES, start=2):
        ws.append([
            name,
            100000 + idx * 1000,
            25.0 + idx,
            f"UEB / National Script ({name})",
            "JP1 2-3 + J5 5V USB/Li-ion",
            f"National Blind Association & Education Ministry ({name})",
            30,
            f"=G{idx}-15",
            "IAPB Vision Atlas / WHO / UNESCO World Braille Usage",
        ])

    total_row = len(common.APAC_22_COUNTRIES) + 2
    ws.cell(total_row, 1, "TOTAL")
    ws.cell(total_row, 2, f"=SUM(B2:B{total_row-1})")
    ws.cell(total_row, 8, f"=SUM(H2:H{total_row-1})")
    wb.save(str(xlsx_path))

    d = docx.Document()
    d.add_paragraph("22-Country Asia-Pacific Expansion Summary")
    d.add_paragraph(", ".join(c[0] for c in common.APAC_22_COUNTRIES))
    d.save(str(docx_path))

    _build_valid_pdf(pdf_path, ["22-Country Asia-Pacific Expansion Summary\n" + ", ".join(c[0] for c in common.APAC_22_COUNTRIES)])
    return xlsx_path, docx_path, pdf_path


def _build_valid_qa(tmp_path: Path) -> tuple[Path, Path]:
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
    for i in range(1, 21):
        topic = topics[(i - 1) % len(topics)]
        q_line = f"Q{i}. {topic}"
        p_ans = "Punchy Answer: BrailleBridge solves silent multi-student Braille typing at $11.70 parts BOM."
        e_ans = "Expanded Answer: Field trials at BERDO and Dhaka University with Sightsavers confirmed silent Outemu Red chording. Multi-ESP32 BLE and USB failover keep exam labs reliable. Mini V0 remains early-stage R&D."
        slide_id = f"Appendix Slide ID: A{((i - 1) % 7) + 1} (Slide {16 + ((i - 1) % 7)})"
        comp = "Judge Composure Note: Acknowledge the question calmly, cite local data, and pivot to the Appendix slide."
        for ln in (q_line, p_ans, e_ans, slide_id, comp):
            d.add_paragraph(ln)
            lines_for_pdf.append(ln)

    d.save(str(docx_path))
    _build_valid_pdf(pdf_path, ["\n".join(lines_for_pdf[:50]), "\n".join(lines_for_pdf[50:])])
    return docx_path, pdf_path


# --- Tests ---

def test_transparent_png_helper_and_exclusions():
    good = _make_transparent_png_bytes()
    res_good = common.check_transparent_png(good)
    assert res_good["ok"], res_good
    assert res_good["format"] == "PNG"
    assert res_good["mode"] == "RGBA"
    assert res_good["transparent_ratio"] > 0.005

    opaque_rgb = _make_opaque_png_bytes(mode="RGB")
    assert not common.check_transparent_png(opaque_rgb)["ok"]

    opaque_rgba = _make_opaque_png_bytes(mode="RGBA")
    assert not common.check_transparent_png(opaque_rgba)["ok"]

    jpeg_blob = _make_jpeg_bytes()
    assert not common.check_transparent_png(jpeg_blob)["ok"]

    # Tiny transparent pixel (< 0.5% of 100x100 = 1px = 0.01%) must fail
    tiny_im = Image.new("RGBA", (100, 100), (0, 18, 66, 255))
    tiny_im.putpixel((0, 0), (0, 0, 0, 0))
    buf = io.BytesIO()
    tiny_im.save(buf, format="PNG")
    assert not common.check_transparent_png(buf.getvalue())["ok"]

    # Excluded hashes include real IRL & motor photos when present in workspace
    excluded = common.collect_excluded_image_hashes()
    motor_file = Path(r"C:\Projects\BrailleBridge2\BrailleBridge_Everything\crop_motor.jpg")
    if motor_file.exists():
        assert common.sha256_file(motor_file) in excluded
    berdo_file = Path(r"c:\Projects\braile_bridge\APICTA_Championship_Package\_build\assets\field\berdo_saidul_huq_testing.jpg")
    if berdo_file.exists():
        assert common.sha256_file(berdo_file) in excluded


def test_verify_deck_v2_pass_plain_white_and_cream(tmp_path: Path):
    # Plain hand-editable layout on #FFFFFF canvas with zero crop_motor/crop_servo
    pptx, pdf, html, png_dir = _build_valid_deck_set(tmp_path / "white", canvas_hex="FFFFFF")
    res = verify_deck.verify_deck(pptx, pdf, html, png_dir)
    assert res["ok"], res["errors"]
    assert res["pdf"]["png_count"] == 22
    assert res["pptx"]["slides"][0]["auto_shape_count"] == 0

    # Also passes on #FAF6F0 cream canvas
    pptx2, pdf2, html2, png_dir2 = _build_valid_deck_set(tmp_path / "cream", canvas_hex="FAF6F0")
    res2 = verify_deck.verify_deck(pptx2, pdf2, html2, png_dir2)
    assert res2["ok"], res2["errors"]


def test_verify_deck_v2_adversarial_opaque_image_rejection(tmp_path: Path):
    for key in ("inject_opaque_rgb_pptx", "inject_opaque_rgba_pptx", "inject_jpeg_pptx", "inject_opaque_html"):
        d = tmp_path / key
        pptx, pdf, html, png_dir = _build_valid_deck_set(d, **{key: True})
        res = verify_deck.verify_deck(pptx, pdf, html, png_dir)
        assert not res["ok"], f"{key} should have failed transparent PNG check"
        assert any("Transparent PNG violation" in e for e in res["errors"]), res["errors"]


def test_verify_deck_v2_adversarial_excluded_irl_and_motor_rejection(tmp_path: Path):
    for key in ("inject_irl_berdo_pptx", "inject_irl_du_html", "inject_motor_pptx", "inject_servo_html"):
        d = tmp_path / key
        pptx, pdf, html, png_dir = _build_valid_deck_set(d, **{key: True})
        res = verify_deck.verify_deck(pptx, pdf, html, png_dir)
        assert not res["ok"], f"{key} should have failed strict exclusion check"
        assert any("Excluded IRL/motor image violation" in e for e in res["errors"]), res["errors"]


def test_verify_deck_v2_adversarial_slide13_logo_and_readability(tmp_path: Path):
    # Missing Folder 2 BB2 render on Slide 13
    pptx, pdf, html, png_dir = _build_valid_deck_set(tmp_path / "no_bb2", omit_bb2_render=True)
    res = verify_deck.verify_deck(pptx, pdf, html, png_dir)
    assert not res["ok"]
    assert any("Folder 2 BB2 visual render" in e for e in res["errors"]), res["errors"]

    # Missing Mini V0 / Early R&D label on Slide 13
    pptx, pdf, html, png_dir = _build_valid_deck_set(tmp_path / "no_stage", omit_bb2_stage_label=True)
    res = verify_deck.verify_deck(pptx, pdf, html, png_dir)
    assert not res["ok"]
    assert any("Mini V0 / Early R&D" in e for e in res["errors"]), res["errors"]

    # Missing official BrailleBridge logo
    pptx, pdf, html, png_dir = _build_valid_deck_set(tmp_path / "no_logo", omit_bb_logo=True)
    res = verify_deck.verify_deck(pptx, pdf, html, png_dir)
    assert not res["ok"]
    assert any("official BrailleBridge logo" in e for e in res["errors"]), res["errors"]

    # Partner logo leak on Slide 4
    pptx, pdf, html, png_dir = _build_valid_deck_set(tmp_path / "leak", leak_partner_slide4=True)
    res = verify_deck.verify_deck(pptx, pdf, html, png_dir)
    assert not res["ok"]
    assert any("Partner logo isolation" in e for e in res["errors"]), res["errors"]

    # >35 body words on Slide 3
    pptx, pdf, html, png_dir = _build_valid_deck_set(tmp_path / "words", extra_words_slide3=True)
    res = verify_deck.verify_deck(pptx, pdf, html, png_dir)
    assert not res["ok"]
    assert any("exceed 35 body words" in e for e in res["errors"]), res["errors"]

    # >2 sentence paragraph on Slide 5
    pptx, pdf, html, png_dir = _build_valid_deck_set(tmp_path / "sent", three_sent_slide5=True)
    res = verify_deck.verify_deck(pptx, pdf, html, png_dir)
    assert not res["ok"]
    assert any(">2-sentence paragraphs" in e for e in res["errors"]), res["errors"]

    # Missing speaker notes on Slide 12
    pptx, pdf, html, png_dir = _build_valid_deck_set(tmp_path / "notes", omit_notes_slide12=True)
    res = verify_deck.verify_deck(pptx, pdf, html, png_dir)
    assert not res["ok"]
    assert any("speaker notes" in e for e in res["errors"]), res["errors"]


def test_full_e2e_v2_and_stale_citations(tmp_path: Path):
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

    bad_sdx, _ = _build_valid_script(tmp_path / "gen_bad_script", stale_180ms=True)
    (pkg / "02_Pitch_Script_and_Demo/BrailleBridge_APICTA_Pitch_Script_and_Demo.docx").write_bytes(bad_sdx.read_bytes())
    (dl / "02_Pitch_Script_and_Demo/BrailleBridge_APICTA_Pitch_Script_and_Demo.docx").write_bytes(bad_sdx.read_bytes())
    bad_pkg_res = verify_package_and_citations.verify_package_and_citations(pkg, dl)
    assert not bad_pkg_res["ok"]
    assert any("180 ms" in e for e in bad_pkg_res["errors"])
