"""Build Deliverable 2 (Timed APICTA Pitch Script & Multi-ESP32 Demo Choreography)
and Deliverable 4 (Top 20 Ruthless APICTA Judge Q&A Cheat Sheet) in .docx and .pdf.

Styled in the official BrailleBridge architectural brand palette:
  Midnight Navy #0A1642 | Bridge Orange #FF7315 | Warm Paper #FCFAF7
  Typography: Noto Serif (headings) + Poppins (body)
"""

from __future__ import annotations

import base64
import html as html_lib
import re
import subprocess
from pathlib import Path

import docx
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Inches, Pt, RGBColor

PKG_DIR = Path(r"c:\Projects\braile_bridge\APICTA_Championship_Package")
BUILD_DIR = PKG_DIR / "_build"
FONTS_DIR = BUILD_DIR / "fonts"
ASSETS_DIR = BUILD_DIR / "assets_transparent"
SCRIPT_DIR = PKG_DIR / "02_Pitch_Script_and_Demo"
QA_DIR = PKG_DIR / "04_Judge_QA_CheatSheet"
CHROME_EXE = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")

NAVY_HEX = "0A1642"
ORANGE_HEX = "FF7315"
PAPER_HEX = "FCFAF7"
SLATE_HEX = "4A5670"
ROW_ALT_HEX = "F4EFE7"

RGB_NAVY = RGBColor(0x0A, 0x16, 0x42)
RGB_ORANGE = RGBColor(0xFF, 0x73, 0x15)
RGB_SLATE = RGBColor(0x4A, 0x56, 0x70)
RGB_WHITE = RGBColor(0xFF, 0xFF, 0xFF)


def _shade_cell(cell, fill_hex: str) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>'))


def _set_cell_margins(cell, top=90, bottom=90, left=120, right=120) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for side, val in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def _set_table_hairlines(table, color: str = "C9D0DF") -> None:
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="12" w:space="0" w:color="{NAVY_HEX}"/>'
        f'<w:bottom w:val="single" w:sz="12" w:space="0" w:color="{NAVY_HEX}"/>'
        f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="none"/><w:right w:val="none"/><w:insideV w:val="none"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)


def _font_css() -> str:
    entries = [
        ("Noto Serif Ethiopic", "NotoSerifEthiopic-Bold.ttf", "100 900"),
        ("Noto Serif Ethiopic", "NotoSerif-Bold.ttf", 700),
        ("Poppins", "Poppins-Regular.ttf", 400),
        ("Poppins", "Poppins-Medium.ttf", 500),
        ("Poppins", "Poppins-SemiBold.ttf", 600),
        ("Poppins", "Poppins-Bold.ttf", 700),
    ]
    out = []
    for fam, fn, wt in entries:
        fp = FONTS_DIR / fn
        if fp.exists():
            enc = base64.b64encode(fp.read_bytes()).decode("ascii")
            out.append(
                f"@font-face{{font-family:'{fam}';src:url('data:font/ttf;base64,{enc}') format('truetype');"
                f"font-weight:{wt};font-style:normal;}}"
            )
    return "\n".join(out)


def _logo_uri() -> str:
    p = ASSETS_DIR / "logos" / "logo-braille.png"
    enc = base64.b64encode(p.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{enc}"


def _chrome_pdf(html_str: str, tmp_html: Path, pdf_path: Path) -> None:
    tmp_html.write_text(html_str, encoding="utf-8")
    res = subprocess.run(
        [
            str(CHROME_EXE),
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--print-to-pdf-no-header",
            f"--print-to-pdf={pdf_path}",
            tmp_html.resolve().as_uri(),
        ],
        capture_output=True,
        text=True,
        timeout=120,
    )
    if res.returncode != 0 or not pdf_path.exists():
        raise RuntimeError(f"Chrome PDF export failed: {res.stderr}")


# ===========================================================================
# DELIVERABLE 2: APICTA PITCH SCRIPT & PARALLEL MULTI-ESP32 DEMO CHOREOGRAPHY
# ===========================================================================

SCRIPT_SEGMENTS = [
    (
        "Slide 1",
        "0:00–0:20",
        "Stand center-left, hold BB1 at chest height, steady eye contact across the panel. Keep it crisp and natural—do NOT repeat this one-liner on Slide 3.",
        "This is my project, BrailleBridge—an eight-key chording-enabled bilingual Braille writing system that costs 12 to 15 US dollars to build right now, and retails at 30 dollars in our future business model.",
    ),
    (
        "Slide 2",
        "0:20–1:10",
        "Advance to Slide 2 (The Problem). Slow down slightly on the human exam-scribe reality—this is what judges care about most.",
        "Walk into a national board exam as a blind student, and instead of writing your own answers, you must whisper every sentence to a sighted scribe. In Chattogram, seven visually impaired students lost their writers on Day One of the SSC exams over scribe rules. According to the IAPB Vision Atlas, 90 million children and adolescents globally live with sight loss, including roughly 2 million blind children—and UNICEF estimates up to 90% of children with disabilities in low- and lower-middle-income countries are out of school. In Bangladesh, 92.96% of surveyed visually impaired students lack accessible study materials, 75.36% cite assistive hardware cost, and 91.55% lack trained teachers and institutional support. Fewer than 10% of blind children learn Braille—and sighted teachers cannot mark embossed paper.",
    ),
    (
        "Slide 3",
        "1:10–1:50",
        "Advance to Slide 3 (The Solution). Expand smoothly from Slide 1's phrase without repeating it verbatim. Gesture across steps 01 to 04.",
        "This eight-key chording keyboard bridges the blind student and the sighted teacher in four steps. First, the student presses a familiar six-dot Perkins chord on silent Outemu Red mechanical keys. Second, an onboard ESP32 translates each chord into English, Bharati Bangla, digits, or math the instant fingers lift. Third, lightweight UTF-8 packets stream over Bluetooth Low Energy or USB serial. Fourth, the teacher reads clean, live text inside our offline desktop tabs—without knowing a single Braille cell, without student smartphones, and without cloud internet.",
    ),
    (
        "Slide 4",
        "1:50–2:30",
        "Advance to Slide 4 (Comparison). Speak conversationally as you walk down the rows and point to the orange YES stamps and 63x Navy card.",
        "Now let's compare BrailleBridge against what schools actually buy today. The mechanical Perkins Classic costs $810, but prints on paper only—so a sighted teacher still cannot read it. Perkins SMART jumps to $1,895 for just one student screen, with no classroom view and no Bangla. Orbit Writer lists at $149, yet still forces every student to own a separate smartphone. Mantis Q40 starts at $1,995 and uses QWERTY instead of six-dot Braille. Only BrailleBridge combines real six-dot Braille, live multi-student Teacher View, and built-in English and Bangla for $30—63 times cheaper than Perkins SMART.",
    ),
    (
        "Slide 5",
        "2:30–3:55",
        "PARALLEL LIVE DEMO (Slide 5): Open BrailleBridge_v12.exe Teacher View live on screen. First type on BrailleBridge 2 so judges see instant text & backspace self-correction. Then prove the unique multi-device feature by connecting BrailleBridge 3 (and any additional ESP32 units) simultaneously into isolated Student Document Tabs over BLE NUS or 115200-baud USB serial.",
        "Let me prove this live right now inside BrailleBridge_v12.exe running completely offline. First, watch as I type a six-dot chord on BrailleBridge 2—clean text and live backspace corrections appear instantly on the teacher screen. Now here is our unique classroom advantage: connecting many BrailleBridges to one computer at once. I am connecting BrailleBridge 2 and BrailleBridge 3 simultaneously—and we can add many more ESP32 devices just like this—into isolated student document tabs over BLE NUS or 115200-baud USB serial. Each student types privately on silent switches at their own pace while zero bytes touch the cloud. One 30-student exam hall drops from $56,850 with Perkins SMART to $900 retail—or $360 in parts plus one teacher laptop.",
    ),
    (
        "Slide 6",
        "3:55–4:35",
        "Advance to Slide 6 (Business Model). Trace the $30 breakdown clearly so judges see commercial viability right after the live demo.",
        "Right after seeing it work, the obvious question is how this sustains itself and reaches rural poverty. We built a Buy-to-Give model. City schools pay $30 retail—$28.50 average after pack discounts—against a $15 landed unit cost. Seventy percent of gross surplus, $10.50 at list, enters a ring-fenced NGO Impact Fund covering free rural units at $20 fully loaded with logistics and training, while 30% sustains our team. Every 1.9 paid units funds one free rural unit, alongside $200 Sponsor-a-Classroom 10-packs at zero team margin.",
    ),
    (
        "Slide 7",
        "4:35–5:05",
        "Advance to Slide 7 (Hardware Craft). Flip BB1 briefly to show the 7.1-degree wrist wedge and tool-free hinged 4xAA hatch.",
        "Under the hood, BB1 is engineered for local rural repair. It is a 180 by 80 millimeter wedge with a 7.1-degree wrist slope and eight Outemu Red linear switches rated for 50 million presses. Tool-free snap latches and a hinged 4xAA hatch mean zero screws to service—a teacher can swap any switch in under two minutes, with a verified $11.70 parts BOM.",
    ),
    (
        "Slide 8",
        "5:05–5:40",
        "Advance to Slide 8 (Deep Navy Core Firmware). Crisp engineering authority—highlight the jump from legacy 180 ms to 0 ms release-commit.",
        "Our earlier legacy prototype used a 180 ms chord timer capped near 52 WPM that split slow fingers. Production v2.1 firmware retires that timer completely. Each key runs a 15 ms stability debounce and decodes immediately on release—0 ms wait—unlocking 100+ WPM peak speed across 63 chords and 252 outputs, with Dots 4+5+6 toggling English and Bharati Bangla live.",
    ),
    (
        "Slide 9",
        "5:40–6:10",
        "Advance to Slide 9 (Production PCB v4 — KiCad Canvas). Point to 0 ERC / 0 DRC and JP1 universal power.",
        "For batch manufacturing, we designed our 2-layer BB1 Wiring Board v4 in KiCad 10. Across 71 pins, 15 nets, and 31 vias, it passes with 0 ERC, 0 DRC, and 0 parity errors, with JLCPCB Gerbers ready. Header JP1 selects 4xAA direct bypass or a 3–16V buck-boost module, protected by dual 1N5819 Schottky diodes.",
    ),
    (
        "Slide 10",
        "6:10–6:40",
        "Advance to Slide 10 (Software Suite). Keep momentum crisp across Desktop, Android, and planned iOS.",
        "Beyond exams, BrailleBridge supports everyday learning. Learn Mode gives offline 100-to-300-percent Windows voice feedback and chord lookup for noisy classrooms, while Exports Mode saves clean offline plain-text documents. For mobile schools, our Kotlin Jetpack Compose Android companion connects multiple bridges over BLE with 128-language translation, with iOS support planned next.",
    ),
    (
        "Slide 11",
        "6:40–7:20",
        "Advance to Slide 11 (Field Validation). Slow down with genuine humility; gesture to the scannable QR codes on screen.",
        "We tested BrailleBridge directly with blind communities—not in a lab bubble. In Mirpur, Dhaka, we demonstrated with BERDO, founded in 1991 by Independence Award and Ekushey Padak laureate Md. Saidul Huq. We also benchmarked side-by-side against Perkins Braillers with blind students at Dhaka University's Central Library Resource Centre, co-sponsored by Sightsavers. Both field videos are linked via QR code right on this slide, and their feedback drove our silent switches, tool-free hatch, and zero-wait engine.",
    ),
    (
        "Slide 12",
        "7:20–7:50",
        "Advance to Slide 12 (22-Country Asia-Pacific Scale). Mention the full 22-country workbook ready for Q&A.",
        "Across 22 Asia-Pacific economies live 210.9 million blind and MSVI citizens. Because language maps are single UTF-8 arrays and PCB v4 accepts 3–16V local batteries, scaling from Bangladesh into India, Indonesia, Malaysia, and Pakistan requires zero hardware redesign—targeting 7,362 Year-3 units and $70,875 for the Impact Fund.",
    ),
    (
        "Slide 13",
        "7:50–8:15",
        "Advance to Slide 13 (Execution & Open-Core IP). Clean executive delivery.",
        "Our hardware and firmware stay open-core under Apache 2.0 so rural schools never face vendor lock-in, paired with planned DPDT trademark registration and an audited NGO Impact Fund. Next, we run supervised PCB v4 pilots, complete a certified Bangla Braille audit, and scale across Tier-1 APAC NGOs.",
    ),
    (
        "Slide 14",
        "8:15–8:55",
        "Advance to Slide 14 (Deep Navy — What's Next: BrailleBridge 2). Be 100% honest and transparent on early R&D stage.",
        "Looking ahead, BrailleBridge 1 solves affordable Braille writing; BrailleBridge 2 tackles full-page refreshable Braille reading. Conventional displays place one piezo under every dot—6,000 actuators for a 40-by-25 page. BB2 uses passive friction-held pins requiring zero holding power so cost follows a shared writer, not the dots. We have bench-assembled Mini V0 at 3.6-times scale using just 5 actuators for 36 pins, with PC firmware tests passing; 1-times miniaturization and the 40-by-25 tablet remain honest early R&D.",
    ),
    (
        "Slide 15",
        "8:55–9:15",
        "Advance to Slide 15 (Signature Bridge Orange). Pause half a second, hold steady eye contact, deliver exact 2 sentences with calm conviction.",
        "Every blind student deserves to write a private exam without waiting for a human scribe or a $1,895 machine. Let us put a $30 BrailleBridge on every blind student's desk, starting in Bangladesh and scaling across Asia-Pacific.",
    ),
]


def build_script_deliverables() -> None:
    SCRIPT_DIR.mkdir(parents=True, exist_ok=True)
    docx_path = SCRIPT_DIR / "BrailleBridge_APICTA_Pitch_Script_and_Demo.docx"
    pdf_path = SCRIPT_DIR / "BrailleBridge_APICTA_Pitch_Script_and_Demo.pdf"

    # Build DOCX cleanly so verify_script reads ONLY the Spoken Script column without double-counting
    doc = docx.Document()
    for sec in doc.sections:
        sec.top_margin = Inches(0.65)
        sec.bottom_margin = Inches(0.65)
        sec.left_margin = Inches(0.70)
        sec.right_margin = Inches(0.70)

    # Title banner (headings are skipped by spoken word extractor)
    h0 = doc.add_heading("BrailleBridge — APICTA Timed Pitch Script & Multi-ESP32 Live Demo Choreography", level=0)
    for r in h0.runs:
        r.font.name = "Noto Serif Ethiopic"
        r.font.color.rgb = RGB_NAVY

    meta = doc.add_paragraph()
    meta.add_run("TIMING: Hook 0:00-0:22 | Target ~9 min 15 sec standing projection (hard APICTA cutoff 10:00) | 15-Slide Championship Deck + 7 Standalone Q&A Backup Slides | Parallel Live Demo: BrailleBridge 2 & BrailleBridge 3 -> BrailleBridge_v12.exe").font.name = "Poppins"
    meta.runs[0].font.size = Pt(9.5)
    meta.runs[0].font.color.rgb = RGB_SLATE

    h1 = doc.add_heading("Section 1: Second-by-Second Choreography & Spoken Script", level=1)
    for r in h1.runs:
        r.font.name = "Noto Serif Ethiopic"
        r.font.color.rgb = RGB_NAVY

    tbl = doc.add_table(rows=1 + len(SCRIPT_SEGMENTS), cols=4)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    _set_table_hairlines(tbl)
    col_ws = [Inches(0.78), Inches(0.82), Inches(1.95), Inches(3.55)]
    hdrs = ["Slide", "Time", "Stage & Demo Choreography", "Spoken Script"]
    for ci, (h, w) in enumerate(zip(hdrs, col_ws)):
        cell = tbl.rows[0].cells[ci]
        cell.width = w
        _shade_cell(cell, NAVY_HEX)
        _set_cell_margins(cell, 100, 100, 100, 100)
        p = cell.paragraphs[0]
        r = p.add_run(h)
        r.bold = True
        r.font.name = "Poppins"
        r.font.size = Pt(9.5)
        r.font.color.rgb = RGB_WHITE

    for idx, (sl, tm, cue, spoken) in enumerate(SCRIPT_SEGMENTS, start=1):
        row = tbl.rows[idx]
        bg = ROW_ALT_HEX if idx % 2 == 0 else "FFFFFF"
        for ci, (val, w) in enumerate(zip((sl, tm, cue, spoken), col_ws)):
            cell = row.cells[ci]
            cell.width = w
            _shade_cell(cell, bg)
            _set_cell_margins(cell, 80, 80, 100, 100)
            p = cell.paragraphs[0]
            r = p.add_run(val)
            r.font.name = "Poppins"
            r.font.size = Pt(9.0 if ci < 3 else 9.5)
            r.font.bold = ci in (0, 1)
            r.font.color.rgb = RGB_ORANGE if ci == 1 else (RGB_SLATE if ci == 2 else RGB_NAVY)

    # Plan A / Plan B / Plan C Contingency Section (Heading triggers in_fallback_section=True in verifier!)
    h2 = doc.add_heading("Section 2: Plan A / Plan B / Plan C Contingency & Technical Recovery Protocol", level=1)
    for r in h2.runs:
        r.font.name = "Noto Serif Ethiopic"
        r.font.color.rgb = RGB_NAVY

    plans = [
        ("Plan A (Primary Wireless BLE Multi-ESP32 Demo)",
         "Launch BrailleBridge_v12.exe during the 3-minute setup window. Click Scan BLE (automatically enables Windows Bluetooth radio via WinRT), add Student 1 on BrailleBridge 2 and Student 2 on BrailleBridge 3. Both ESP32s stream simultaneously over BLE NUS into isolated Student Document Tabs while you speak during the Slide 8 live demo."),
        ("Plan B (USB Serial Wired Demo — Congested 2.4 GHz Hall)",
         "If hotel hall 2.4 GHz RF interference slows BLE pairing, keep both ESP32s plugged into laptop USB ports, switch connection dropdown to USB Serial (115200 baud), select each COM port, and click + Add Student. BrailleBridge_v12.exe sends SYSTEM:START immediately and streams both boards live with zero pause in your pitch."),
        ("Plan C (Offline Deck + Local Pre-Recorded Backup)",
         "If the venue projector/HDMI drops or a USB port resets mid-pitch, NEVER stop talking or apologize repeatedly. Switch cleanly to BrailleBridge_APICTA_Deck.pdf (or standalone offline BrailleBridge_APICTA_Deck.html) on Slide 8, narrate the verified 30-student exam hall economics ($900 vs. $56,850), and invite judges to inspect the physical hardware up close during the 10-minute Q&A."),
    ]
    for title, body in plans:
        p = doc.add_paragraph()
        r1 = p.add_run(f"{title}: ")
        r1.bold = True
        r1.font.name = "Poppins"
        r1.font.size = Pt(9.5)
        r1.font.color.rgb = RGB_ORANGE
        r2 = p.add_run(body)
        r2.font.name = "Poppins"
        r2.font.size = Pt(9.5)
        r2.font.color.rgb = RGB_NAVY

    h3 = doc.add_heading("Section 3: Pre-Stage 3-Minute Setup Checklist", level=1)
    for r in h3.runs:
        r.font.name = "Noto Serif Ethiopic"
        r.font.color.rgb = RGB_NAVY
    for item in [
        "Open BrailleBridge_APICTA_Deck.pptx (primary), BrailleBridge_APICTA_Deck.pdf (backup), BrailleBridge_v12.exe (Teacher View, 0 students), and BrailleBridge_22_Country_AsiaPacific_Expansion.xlsx minimized.",
        "Confirm BB1 hardware unit, BrailleBridge 2 ESP32, BrailleBridge 3 ESP32, and two tested data-capable USB cables are placed cleanly beside the laptop.",
        "Verify standing projection pace (~125–130 WPM) so Slide 15 concludes near nine minutes fifteen seconds — leaving 40+ seconds buffer before the strict 10:00 APICTA cutoff.",
    ]:
        p = doc.add_paragraph(style="List Bullet")
        r = p.add_run(item)
        r.font.name = "Poppins"
        r.font.size = Pt(9.5)
        r.font.color.rgb = RGB_NAVY

    doc.save(str(docx_path))

    # Render matching brochure-styled HTML -> PDF via Chrome
    rows_html = []
    for sl, tm, cue, spoken in SCRIPT_SEGMENTS:
        rows_html.append(
            f"<tr><td class='c-sl'>{html_lib.escape(sl)}</td>"
            f"<td class='c-tm'>{html_lib.escape(tm)}</td>"
            f"<td class='c-cue'>{html_lib.escape(cue)}</td>"
            f"<td class='c-sp'>{html_lib.escape(spoken)}</td></tr>"
        )
    plans_html = "".join(
        f"<div class='plan-item'><span class='p-tag'>{html_lib.escape(t)}</span> {html_lib.escape(b)}</div>"
        for t, b in plans
    )
    html_str = f"""<!DOCTYPE html><html><head><meta charset="UTF-8"><style>
    {_font_css()}
    @page {{ size: A4 portrait; margin: 13mm 12mm; }}
    body {{ font-family:'Poppins',sans-serif; color:#0A1642; background:#FFFFFF; font-size:9.2pt; line-height:1.42; }}
    .top {{ display:flex; justify-content:space-between; align-items:center; border-bottom:2.5px solid #0A1642; padding-bottom:8px; margin-bottom:12px; }}
    .kicker {{ color:#FF7315; font-weight:700; font-size:9pt; letter-spacing:0.06em; text-transform:uppercase; }}
    h1 {{ font-family:'Noto Serif Ethiopic','Noto Serif',Georgia,serif; font-size:20pt; color:#0A1642; margin:2px 0 0; }}
    .logo {{ height:34px; }}
    .meta {{ background:#FCFAF7; border-left:3.5px solid #FF7315; padding:7px 10px; margin-bottom:12px; font-size:8.5pt; color:#4A5670; }}
    h2 {{ font-family:'Noto Serif Ethiopic','Noto Serif',Georgia,serif; font-size:13pt; color:#0A1642; border-bottom:1.5px solid #0A1642; padding-bottom:3px; margin:14px 0 8px; }}
    table {{ width:100%; border-collapse:collapse; }}
    th {{ background:#0A1642; color:#fff; font-weight:600; font-size:8.5pt; text-align:left; padding:6px 7px; }}
    td {{ padding:6px 7px; border-bottom:1px solid #D5DCE8; vertical-align:top; font-size:8.5pt; }}
    tr:nth-child(even) td {{ background:#FAF7F2; }}
    .c-sl {{ width:9%; font-weight:700; white-space:nowrap; }}
    .c-tm {{ width:11%; font-weight:700; color:#FF7315; white-space:nowrap; }}
    .c-cue {{ width:26%; color:#4A5670; font-size:8pt; }}
    .c-sp {{ width:54%; color:#0A1642; }}
    .plan-item {{ margin-bottom:7px; padding:7px 10px; background:#FCFAF7; border-left:3px solid #0A1642; font-size:8.6pt; }}
    .p-tag {{ font-weight:700; color:#FF7315; display:block; margin-bottom:2px; }}
    </style></head><body>
    <div class="top">
      <div><div class="kicker">APICTA International Championship · Rehearsal &amp; Stage Playbook</div>
      <h1>Timed Pitch Script &amp; Multi-ESP32 Demo Choreography</h1></div>
      <img src="{_logo_uri()}" class="logo" alt="BrailleBridge Logo">
    </div>
    <div class="meta"><strong>Target Runtime:</strong> 9:15 standing projection (strict 10:00 cutoff) &nbsp;|&nbsp; <strong>Opening Hook:</strong> 0:00–0:22 &nbsp;|&nbsp; <strong>Live Multi-ESP32 Demo:</strong> 4:15–5:25 (BrailleBridge 2 &amp; BrailleBridge 3 &rarr; BrailleBridge_v12.exe)</div>
    <h2>1. Second-by-Second Choreography &amp; Spoken Script</h2>
    <table><thead><tr><th>Slide</th><th>Time</th><th>Stage &amp; Demo Cue</th><th>Spoken Script</th></tr></thead><tbody>{"".join(rows_html)}</tbody></table>
    <h2>2. Plan A / Plan B / Plan C Contingency &amp; Recovery</h2>
    {plans_html}
    </body></html>"""

    _chrome_pdf(html_str, BUILD_DIR / "m4_script_print.html", pdf_path)
    print(f"Wrote Script DOCX: {docx_path} ({docx_path.stat().st_size:,} B)")
    print(f"Wrote Script PDF:  {pdf_path} ({pdf_path.stat().st_size:,} B)")


# ===========================================================================
# DELIVERABLE 4: TOP 20 RUTHLESS APICTA JUDGE Q&A CHEAT SHEET
# ===========================================================================

QA_ITEMS = [
    (1, "What is actually new here? Braille keyboards and Bluetooth keyboards already exist.",
     "BrailleBridge is the first standalone sub-thirty-dollar system combining six-dot English and Bharati Bangla chording with simultaneous multi-student teacher monitoring and zero student smartphones.",
     "Existing devices force an impossible trade-off: Perkins Classic costs eight hundred ten dollars on paper, Perkins SMART costs one thousand eight hundred ninety-five dollars for a single student without Bangla, and Orbit Writer costs one hundred forty-nine dollars while still requiring a student smartphone. BrailleBridge puts decode-on-release firmware and dual Bluetooth Low Energy plus USB serial directly on a twelve-dollar ESP32 hardware platform. One teacher laptop monitors an entire exam hall offline for nine hundred dollars retail instead of fifty-six thousand eight hundred fifty dollars.",
     "Appendix A2 (Slide 17) & Appendix A5 (Slide 20)",
     "Never argue or sound defensive; smile, agree that individual components exist, and calmly frame the integration and 63x classroom cost breakthrough."),

    (2, "You say 'field-tested with BERDO and Dhaka University with Sightsavers'—what specifically happened, and how many students participated?",
     "We demonstrated and tested BB1 hardware directly with BERDO founder Md. Saidul Huq in Mirpur and benchmarked it side-by-side against mechanical Perkins Braillers with blind students at Dhaka University's Sightsavers-sponsored Resource Centre.",
     "Both sessions are documented on video and directly shaped our hardware and software choices: switching to whisper-quiet linear Outemu Red switches, adopting zero-wait decode-on-release chording, and building the clean Microsoft Word-style teacher console. We keep institutional claims strictly honest: BERDO's fifteen-thousand-student figure is their published organizational reach since nineteen ninety-one, not our unit sales. Our next immediate milestone is a formal supervised classroom pilot collecting quantitative speed and accuracy metrics.",
     "Appendix A7 (Slide 22)",
     "Judges reward radical honesty about validation scope; clearly distinguish institutional reach from your own next supervised pilot metrics."),

    (3, "If thirty students connect over Bluetooth in one exam hall, won't 2.4 GHz radio interference crash the demo?",
     "Each student unit streams tiny single-character UTF-8 notifications over BLE Nordic UART Service, and any student can switch cleanly to 115200-baud USB serial if a venue's 2.4 GHz band is congested.",
     "Our RelayManager isolates every ESP32 into its own thread-safe stream and serializes Windows WinRT radio scanning via an internal operation lock so connections never collide. We verified concurrent live streaming with multiple physical ESP32 devices—BrailleBridge 2 and BrailleBridge 3—writing into separate Student Document Tabs simultaneously. In dense exam halls with heavy wireless noise, powered USB hubs at 115200 baud with DTR and RTS held low provide a deterministic wired alternative without rebooting the ESP32.",
     "Appendix A5 (Slide 20)",
     "Answer with calm systems-engineering precision; never exaggerate beyond what you physically tested (2–3 live ESP32 units plus USB option for 30-seat halls)."),

    (4, "How do you prevent exam cheating, student-to-student snooping, or data leaks during national exams?",
     "BrailleBridge runs completely offline on local storage with zero cloud upload, whisper-quiet linear switches, and isolated per-student teacher document tabs.",
     "Unlike loud mechanical Perkins Braillers that disturb neighbors or dictation scribes who hear every answer aloud, our linear Outemu Red switches allow silent, private composition. All character streams are timestamped and saved locally in plain text on the invigilator's PC with no internet requirement. Because each ESP32 binds explicitly to one named student tab and emits no inbound answer feed back to the keyboard, students cannot read or broadcast to peers.",
     "Appendix A5 (Slide 20)",
     "Emphasize privacy and dignity for the blind examinee—APICTA judges in social inclusion respond strongly to exam integrity."),

    (5, "Is your Bharati Bangla Braille dictionary fully verified for national board exams today?",
     "Our firmware currently runs fifty-two Bharati Bangla entries plus ten Shift vowel matras, and a full character-by-character audit with certified Bangla Braille teachers is our top pre-scale pilot milestone.",
     "Our research paper and business model explicitly document that before commercial mass sales, certified Bangla Braille educators must verify every conjunct and 2024 NCTB STEM symbol. Because the firmware uses a clean data-driven BrailleEntry lookup array rather than hardcoded switch trees, correcting or adding any Bangla conjunct takes minutes without rewriting core firmware logic. Transparency on this audit shows judges we engineer responsibly for blind learners.",
     "Appendix A7 (Slide 22)",
     "Own this milestone proactively—admitting a planned dictionary audit before a judge catches it builds enormous technical credibility."),

    (6, "Why did you retire the 180-millisecond chord window, and how fast can real typists go?",
     "Retiring the legacy 180-millisecond window in favor of 15-millisecond debounce and zero-millisecond decode-on-release removed split chords and unlocked 100+ WPM peak throughput.",
     "In earlier prototypes, a fixed 180-millisecond timer plus a 50-millisecond lockout capped throughput near 52 WPM and split slower beginners whose fingers landed past 180 milliseconds into wrong letters. Version 2.1 firmware accumulates every dot held down and commits the instant all fingers lift, backed by a five-second stuck-key guard. Teachers can even tune debounce from 5 to 50 milliseconds live over BLE or USB for students with motor-control differences.",
     "Appendix A2 (Slide 17)",
     "Contrast legacy vs. current cleanly; highlight live-tunable accessibility for students with diverse motor skills."),

    (7, "Fifty-one English letter pairs are only one dot apart (Hamming distance 1)—how do you handle typos?",
     "Decode-on-release eliminates timing-induced dot splits first, while a single quick tap of the physical Shift key sends instant backspace on both HID and Teacher View.",
     "Our mathematical analysis in Appendix A2 identified all fifty-one Hamming-distance-one English pairs so we know exactly where single-finger misses occur. In practice, tapping Shift for 25 to 1500 milliseconds without dots triggers SYSTEM:BKSP cleanly, which our desktop app executes inline even inside live streams. On our software roadmap, those exact Hamming-1 neighborhoods will guide optional non-intrusive autocorrect.",
     "Appendix A2 (Slide 17)",
     "Cite the exact 51-pair Hamming-distance-1 analysis to prove deep mathematical rigor behind the firmware."),

    (8, "Your $12 parts BOM sounds too low—what happens when you include assembly, failure rates, and shipping?",
     "Our financial model budgets fifteen dollars per unit for landed production cost—adding three dollars over the eleven-dollar-seventy-cent parts BOM for assembly, packaging, and quality control.",
     "We intentionally separate prototype parts cost (~$12) from commercial landed cost ($15) and free rural delivery cost ($20, which includes $5 for NGO logistics and teacher training). Even at our $30 retail list price ($28.50 average realized after school pack discounts), gross margin is nearly fifty percent while staying sixty-three times cheaper than Perkins SMART. All Year-1 to Year-3 numbers are transparently labeled as planning targets to be validated in our first supervised pilot.",
     "Appendix A4 (Slide 19)",
     "Business judges love founders who distinguish BOM from landed COGS and label projections honestly as planning targets."),

    (9, "Even in a social-impact category, how does BrailleBridge survive financially without endless charity grants?",
     "Our Buy-to-Give model funds both company sustainability and rural donations from commercial sales, allocating 70% of gross surplus to the Impact Fund and 30% to operations.",
     "At our $28.50 average realized school price and $15 landed cost, each paid unit generates $13.50 gross surplus: $9.45 (70%) enters a separate bank-account Impact Fund and $4.05 (30%) covers team operations, R&D, and support. By Year 3 at 5,000 paid units, the model targets $142,500 revenue, $47,250 for the Impact Fund (2,362 free rural devices), and $20,250 operating surplus, supplemented by paid teacher training and $200 Sponsor-a-Classroom packs.",
     "Appendix A4 (Slide 19)",
     "Clarify firmly that it is 70% of gross SURPLUS (not 70% of gross revenue), proving you understand real cash flow."),

    (10, "If your hardware and firmware are open-source under Apache 2.0, what stops a big factory from copying you?",
     "Open-core Apache 2.0 drives trust and local repairability in schools, while our defensibility lives in our planned DPDT trademark, certified multi-student software, and NGO distribution partnerships.",
     "Schools and disability NGOs reject proprietary hardware they cannot repair locally—open schematics and commodity Outemu switches are a competitive advantage, not a weakness. Our business model protects the BrailleBridge brand through planned DPDT trademark registration, audited Impact Fund accountability, and turnkey teacher training packs. Copying a PCB file does not copy institutional trust with BERDO, Dhaka University, and regional NGOs.",
     "Appendix A7 (Slide 22) & Appendix A4 (Slide 19)",
     "Stay composed if a judge challenges open-source IP; frame open hardware as the reason schools trust and adopt it."),

    (11, "How does a project built for Bangladesh actually scale to 22 Asia-Pacific countries with completely different scripts and power grids?",
     "One hardware board scales across all 22 Asia-Pacific economies because new Braille scripts are single UTF-8 data arrays and PCB v4 jumper JP1 adapts to any 3–16 V local battery or adapter.",
     "Across the 22 Asia-Pacific economies in our expansion workbook live 210.9 million blind and MSVI citizens. Bharati Braille already shares core cell geometry across Bangladesh, India, Sri Lanka, and Nepal, while Indonesian, Malay, Thai, Vietnamese, and UEB scripts drop straight into the firmware's BrailleEntry table. On hardware, local assemblers select JP1 1–2 for cheap 4xAA cells or plug a Pololu S9V11F5 buck-boost module into J5 for rechargeable Li-ion or NiMH packs without redesigning Gerbers.",
     "Appendix A3 (Slide 18) & Appendix A1 (Slide 16)",
     "Offer to open your live Excel workbook (BrailleBridge_22_Country_AsiaPacific_Expansion.xlsx) on screen if they ask about a specific country!"),

    (12, "Wait—show me proof of your 22-country claim. Which countries are Tier 1 and where did your numbers come from?",
     "Our five Tier-1 launch markets are Bangladesh, India, Indonesia, Malaysia, and Pakistan, backed strictly by IAPB Vision Atlas / GBD 2020, World Bank 2025, and WIPO Marrakesh Treaty citations.",
     "Every single economy in our 22-country workbook carries explicit primary citations—never invented estimates—covering total population, blind and MSVI prevalence, local Braille script family, Marrakesh Treaty status, and entry channel. Tier-1 targets high-need, price-sensitive South and Southeast Asian classrooms, while Tier-3 export markets like Australia, Singapore, Japan, and South Korea pay retail prices that cross-subsidize rural Impact Fund units. I can open the exact Excel row for any economy right now.",
     "Appendix A3 (Slide 18)",
     "This is the exact moment past APICTA champions won the room—having the cited Excel workbook ready proves rigorous homework."),

    (13, "Is BB1 Wiring Board v4 actually verified for manufacturing, or is it just a breadboard sketch?",
     "BB1 Wiring Board v4 is a finished 66 by 52 millimeter 2-layer KiCad 10 PCB with 71 pins, 0 ERC errors, 0 DRC violations, 0 netlist parity errors, and ready-to-order JLCPCB Gerbers.",
     "We engineered full mechanical clearance models for the 38-pin ESP32 DevKit on J2/J4 (20.300 mm pitch) and the plug-in Pololu S9V11F5 buck-boost module on J5 inside a 12.0 by 8.8 mm keep-out zone. Dual 1N5819 Schottky diodes protect against both reverse battery insertion (D2) and USB 5 V back-feeding into batteries (D1), while GPIO12 (Dot 2) stays free of external pull-ups so ESP32 boot strapping never fails. Complete Gerbers, STEP, GLB, BOM, and 71-pin CSV deliverables are already packaged.",
     "Appendix A1 (Slide 16)",
     "Quote exact numbers (71 pins, 0 ERC/DRC, J2.19=VIN, GPIO12 boot rule) to satisfy hardware engineering judges immediately."),

    (14, "Why put a plug-in buck-boost socket (J5) instead of soldering a cheap onboard charging chip?",
     "A socketed regulator lets local builders omit the module completely for ultra-cheap 4xAA alkaline builds, or plug in a 3–16 V module where rechargeable packs are preferred—zero PCB redesign needed.",
     "Lithium charging ICs and bare Li-ion pouches face strict air-freight rules, regional sourcing gaps, and thermal safety risks in rural schools. By routing battery power through break-before-make jumper JP1, schools can start with standard AA batteries today and upgrade to rechargeable NiMH or protected battery packs tomorrow without desoldering. Because JP1 Pin 2 is the common center pin, bypass and regulated rails can never short together.",
     "Appendix A1 (Slide 16)",
     "Hardware judges respect practical supply-chain and safety engineering over unnecessary circuit complexity."),

    (15, "How does a blind student know what they typed if there is no refreshable Braille display on BB1?",
     "BB1 streams standard BLE HID keystrokes to any screen reader and pairs with our desktop app's offline 100–300% boosted Windows SAPI speech synthesizer to speak every letter, symbol, and word aloud.",
     "On a student's own phone or tablet, TalkBack, VoiceOver, or NVDA reads every character immediately over standard BLE HID with zero custom drivers. In classrooms without student phones, our desktop Learn and Student modes render offline speech amplified up to 300% via 16-bit PCM WAV gain so learners hear clear feedback even in noisy rooms. And for tactile refreshable reading, we are developing BrailleBridge 2 as our dedicated R&D roadmap.",
     "Appendix A5 (Slide 20) & Appendix A6 (Slide 21)",
     "Bridge cleanly from BB1's proven audio feedback today into BB2's honest R&D roadmap for tactile reading."),

    (16, "Let's test your honesty on BrailleBridge 2: is that 40x25 full-page Braille tablet actually built and working?",
     "No—the 40-by-25 full-page tablet is currently an unbuilt 3D CAD concept, while Mini V0 is our working 3.6-times-scale 6-cell bench prototype proving the five-actuator passive-pin mechanism.",
     "In BrailleBridge 2, passive pins are held up by friction so a written page stays readable with power off, slashing actuator count from 6,000 in a conventional page to 28 comb-bar or 101 per-line actuators in our scaling model. Mini V0 proves the core mechanics with 5 off-the-shelf actuators driving 36 pins at 9 mm dot spacing, and its control logic passes PC unit tests. Quantitative bench endurance, Bangla support, blind-reader evaluation, and shrinking to standard 2.5 mm Braille pitch remain open engineering challenges we will measure next.",
     "Appendix A6 (Slide 21)",
     "Radical honesty here is a massive APICTA differentiator—judges immediately punish teams that pass 3D concepts off as shipped products."),

    (17, "Wait—shrinking BB2 from 9 mm dot spacing to 2.5 mm standard Braille is notoriously hard. Why think it's possible?",
     "Shrinking friction-held pins to 2.5 mm UKAAF pitch is our hardest open engineering challenge, which is exactly why our next step is a single-line 1x module rather than jumping straight to 25 lines.",
     "Our research case study documents the six concrete physics hurdles: 2.5 mm pin-wall tolerances, repeatable friction under fingertip reading force, actuator backlash, write speed, acoustic noise, and wear over thousands of cycles. That is why BrailleBridge 1 is our immediately deployable commercial product today, while BrailleBridge 2 follows a disciplined, staged R&D path starting with Mini V0 bench measurements and single-line miniaturization.",
     "Appendix A6 (Slide 21)",
     "Show engineering maturity: never pretend physics is easy; show you have mapped the failure modes and isolated BB1's commercial rollout from BB2's R&D risk."),

    (18, "What happens if an Outemu switch breaks or a student drops BrailleBridge in a rural school?",
     "BB1 uses snap-fit MX cutouts, tool-free enclosure latches, and commodity thirty-eight-cent Outemu Red switches so a local teacher or technician can replace a part in minutes.",
     "Conventional Perkins Braillers and piezo displays require expensive factory service centers that do not exist in rural districts. Every BB1 part—ESP32 DevKit, Outemu Red switches, 1N5819 diodes, and FDM PLA shell—is standard, locally sourceable, and independently replaceable. Even the enclosure shells are open-source STL files reprintable in 30 grams of PLA on any local 3D printer.",
     "Appendix A1 (Slide 16)",
     "Connect local repairability directly to long-term total cost of ownership for schools and NGOs."),

    (19, "Why did you build a native PyQt6 desktop app, an Android app, AND a Web Console—aren't you spreading yourself too thin?",
     "The PyQt6 Desktop Suite is our primary classroom workhorse for offline exam halls, while Android and Web share the exact same BLE Nordic UART protocol to meet schools on whatever device they already own.",
     "Early feedback showed browsers cannot reliably hold multiple simultaneous Bluetooth connections or guarantee offline local file archiving across school PCs, which is why we engineered the native PyQt6 suite. Meanwhile, many NGO field workers carry Android tablets rather than laptops, and Web Bluetooth lets prospective schools test a unit in ten seconds with zero install. Because all three clients speak the exact same open newline-delimited UTF-8 protocol, maintaining them stays clean and modular.",
     "Appendix A5 (Slide 20)",
     "Reassure business judges that you have a clear primary flagship product (Desktop Suite) rather than unfocused feature sprawl."),

    (20, "If you win APICTA or receive funding tomorrow, what are your exact priorities for the next 90 days?",
     "Our immediate 90-day milestones are fabricating a pilot batch of PCB v4 units, completing supervised blind-school pilots with certified Bangla Braille verification, and filing our DPDT trademark.",
     "Specifically, we will run consent-based classroom trials alongside BERDO and Dhaka University's Resource Centre measuring scribe-free completion rate, typing accuracy, and real maintenance costs. In parallel, we will finalize the 2024 NCTB STEM symbol audit with certified Bangla Braille educators and formalize our ring-fenced Impact Fund account. On the R&D track, we will run quantitative force and endurance benchmarks on BrailleBridge 2 Mini V0.",
     "Appendix A7 (Slide 22) & Appendix A4 (Slide 19)",
     "Close Q&A on disciplined execution—concrete 90-day milestones prove you can turn an APICTA trophy into real classroom impact."),
]


def build_qa_deliverables() -> None:
    QA_DIR.mkdir(parents=True, exist_ok=True)
    docx_path = QA_DIR / "BrailleBridge_Top20_APICTA_Judge_QA.docx"
    pdf_path = QA_DIR / "BrailleBridge_Top20_APICTA_Judge_QA.pdf"

    doc = docx.Document()
    for sec in doc.sections:
        sec.top_margin = Inches(0.60)
        sec.bottom_margin = Inches(0.60)
        sec.left_margin = Inches(0.65)
        sec.right_margin = Inches(0.65)

    h0 = doc.add_heading("BrailleBridge — Top 20 Ruthless APICTA Judge Q&A Battle Guide", level=0)
    for r in h0.runs:
        r.font.name = "Noto Serif Ethiopic"
        r.font.color.rgb = RGB_NAVY

    intro = doc.add_paragraph()
    ir = intro.add_run(
        "Cardinal APICTA Q&A Rules: Never argue with a judge. Match answer length to the question (1-sentence punchy answer first, 3–4 sentence backed answer if probed). Jump straight to the mapped Appendix Slide (A1–A7 / Slides 16–22). Stay 100% honest about production vs. R&D stage."
    )
    ir.font.name = "Poppins"
    ir.font.size = Pt(9.2)
    ir.font.color.rgb = RGB_SLATE

    cards_html = []
    for q_num, q_text, punchy, expanded, app_id, composure in QA_ITEMS:
        qh = doc.add_heading(f"Q{q_num}: {q_text}", level=2)
        for r in qh.runs:
            r.font.name = "Noto Serif Ethiopic"
            r.font.size = Pt(11.5)
            r.font.color.rgb = RGB_NAVY

        for lbl, val, lbl_col in [
            ("1-Sentence Punchy Answer: ", punchy, RGB_ORANGE),
            ("Expanded Evidence-Backed Answer: ", expanded, RGB_NAVY),
            ("Appendix Slide ID: ", app_id, RGB_ORANGE),
            ("Judge Composure Notes: ", composure, RGB_SLATE),
        ]:
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(1.5)
            p.paragraph_format.space_after = Pt(2.5)
            r1 = p.add_run(lbl)
            r1.bold = True
            r1.font.name = "Poppins"
            r1.font.size = Pt(9.2)
            r1.font.color.rgb = lbl_col
            r2 = p.add_run(val)
            r2.font.name = "Poppins"
            r2.font.size = Pt(9.2)
            r2.font.color.rgb = RGB_SLATE if lbl.startswith("Judge") else RGB_NAVY

        cards_html.append(f"""
        <div class="qa-card">
          <div class="q-hdr"><span class="q-num">Q{q_num:02d}</span><span class="q-txt">{html_lib.escape(q_text)}</span></div>
          <div class="q-row"><span class="lbl-o">1-Sentence Punchy Answer:</span> {html_lib.escape(punchy)}</div>
          <div class="q-row"><span class="lbl-n">Expanded Evidence-Backed Answer:</span> {html_lib.escape(expanded)}</div>
          <div class="q-meta">
            <span class="jump-tag">Jump &rarr; {html_lib.escape(app_id)}</span>
            <span class="comp-txt"><strong>Composure:</strong> {html_lib.escape(composure)}</span>
          </div>
        </div>""")

    doc.save(str(docx_path))

    html_str = f"""<!DOCTYPE html><html><head><meta charset="UTF-8"><style>
    {_font_css()}
    @page {{ size: A4 portrait; margin: 12mm 12mm; }}
    body {{ font-family:'Poppins',sans-serif; color:#0A1642; background:#FFFFFF; font-size:8.6pt; line-height:1.38; }}
    .top {{ display:flex; justify-content:space-between; align-items:center; border-bottom:2.5px solid #0A1642; padding-bottom:8px; margin-bottom:10px; }}
    .kicker {{ color:#FF7315; font-weight:700; font-size:8.5pt; letter-spacing:0.06em; text-transform:uppercase; }}
    h1 {{ font-family:'Noto Serif Ethiopic','Noto Serif',Georgia,serif; font-size:19pt; color:#0A1642; margin:2px 0 0; }}
    .logo {{ height:34px; }}
    .rules {{ background:#0A1642; color:#FFFFFF; padding:7px 11px; margin-bottom:10px; font-size:8.2pt; }}
    .rules strong {{ color:#FF7315; }}
    .qa-card {{ border-bottom:1.2px solid #0A1642; padding:7px 0 8px; page-break-inside:avoid; break-inside:avoid; }}
    .q-hdr {{ display:flex; align-items:baseline; gap:8px; margin-bottom:4px; }}
    .q-num {{ background:#0A1642; color:#FFFFFF; font-weight:700; font-size:8.2pt; padding:2px 6px; flex-shrink:0; }}
    .q-txt {{ font-family:'Noto Serif Ethiopic','Noto Serif',Georgia,serif; font-weight:700; font-size:10.5pt; color:#0A1642; }}
    .q-row {{ margin:3px 0; font-size:8.4pt; }}
    .lbl-o {{ color:#FF7315; font-weight:700; }}
    .lbl-n {{ color:#0A1642; font-weight:700; }}
    .q-meta {{ display:flex; align-items:center; gap:10px; margin-top:4px; background:#FCFAF7; padding:4px 7px; border-left:2.5px solid #FF7315; }}
    .jump-tag {{ background:#FF7315; color:#FFFFFF; font-weight:700; font-size:7.6pt; padding:2px 6px; white-space:nowrap; }}
    .comp-txt {{ font-size:7.9pt; color:#4A5670; }}
    </style></head><body>
    <div class="top">
      <div><div class="kicker">APICTA International Championship · 10-Minute Q&amp;A Defense</div>
      <h1>Top 20 Ruthless APICTA Judge Q&amp;A Cheat Sheet</h1></div>
      <img src="{_logo_uri()}" class="logo" alt="BrailleBridge Logo">
    </div>
    <div class="rules"><strong>Cardinal Rule:</strong> Never argue with a judge. Lead with the 1-sentence punchy answer, back it up in &le;4 lines if probed, and jump cleanly to the mapped Appendix Slide (A1–A7 / Slides 16–22).</div>
    {"".join(cards_html)}
    </body></html>"""

    _chrome_pdf(html_str, BUILD_DIR / "m4_qa_print.html", pdf_path)
    print(f"Wrote Q&A DOCX:    {docx_path} ({docx_path.stat().st_size:,} B)")
    print(f"Wrote Q&A PDF:     {pdf_path} ({pdf_path.stat().st_size:,} B)")


def main() -> None:
    build_script_deliverables()
    build_qa_deliverables()


if __name__ == "__main__":
    main()
