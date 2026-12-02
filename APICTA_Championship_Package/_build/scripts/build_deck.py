"""BrailleBridge APICTA Championship Deck Builder (Brochure Architectural Design System v4).

Produces TWO clean, distinct deliverables:
  1. 01_Presentation_Deck/BrailleBridge_APICTA_Deck.{html,pdf,pptx}
     -> EXACTLY 15 SLIDES TOTAL in crisp APICTA Championship pitch order.
  2. 04_Judge_QA_CheatSheet/BrailleBridge_APICTA_QA_Backup_Slides.{html,pdf,pptx}
     -> 7 Standalone Q&A Backup Slides (A1-A7) for rapid judge deep-dives.

Visual Language (100% faithful to user's brochure screenshots + architectural graphic catches):
  - 3 Graph-Paper & Patchwork Canvases: Light Paper (#FAF6F0), Deep Midnight Navy (#001242),
    Signature Bridge Orange (#F26E1E / #FF7315).
  - Editorial Noto Serif Bold underlined headlines + Poppins geometric sans body/labels.
  - Rich graphic catches: patchwork architectural grid tiles, tactile Braille-dot matrix motifs,
    viewfinder corner-bracket frames, left vertical accent rails, ghost section numerals,
    asymmetric Navy/Orange color-blocked panels, illustrated signal diagrams, and crisp stamps.
  - 100% transparent RGBA PNG assets; ZERO IRL BERDO/DU photos; ZERO BB2 motor/servo photos;
    partner logos strictly isolated to Slide 10 and Backup A7.
"""

from __future__ import annotations

import base64
import html as html_lib
import subprocess
from pathlib import Path
from typing import Any

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

PKG_DIR = Path(r"c:\Projects\braile_bridge\APICTA_Championship_Package")
BUILD_DIR = PKG_DIR / "_build"
ASSETS_DIR = BUILD_DIR / "assets_transparent"
FONTS_DIR = BUILD_DIR / "fonts"
DECK_OUT = PKG_DIR / "01_Presentation_Deck"
QA_OUT = PKG_DIR / "04_Judge_QA_CheatSheet"
CHROME_EXE = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")

# Official Brochure Palette
HEX_PAPER = "#FAF6F0"
HEX_NAVY = "#001242"
HEX_NAVY_DEEP = "#000C2E"
HEX_ORANGE = "#F26E1E"
HEX_ORANGE_HI = "#FF7315"
HEX_SLATE = "#4A5568"
HEX_WHITE = "#FFFFFF"

RGB_PAPER = RGBColor(0xFA, 0xF6, 0xF0)
RGB_NAVY = RGBColor(0x00, 0x12, 0x42)
RGB_NAVY_CARD = RGBColor(0x08, 0x1E, 0x58)
RGB_KICAD = RGBColor(0x0B, 0x13, 0x26)
RGB_ORANGE = RGBColor(0xF2, 0x6E, 0x1E)
RGB_ORANGE_HI = RGBColor(0xFF, 0x73, 0x15)
RGB_SLATE = RGBColor(0x4A, 0x55, 0x68)
RGB_WHITE = RGBColor(0xFF, 0xFF, 0xFF)
RGB_SOFT_WHITE = RGBColor(0xE2, 0xE8, 0xF5)
RGB_RULE_LIGHT = RGBColor(0xC8, 0xC4, 0xBC)
RGB_GHOST_LIGHT = RGBColor(0xE9, 0xE1, 0xD6)
RGB_GHOST_DARK = RGBColor(0x0C, 0x22, 0x5C)

BRAILLE_TAGLINE = "⠺⠓⠑⠗⠑⠀⠃⠗⠁⠊⠇⠇⠑⠀⠍⠑⠑⠞⠎⠀⠞⠓⠑⠀⠙⠊⠛⠊⠞⠁⠇⠀⠉⠇⠁⠎⠎⠗⠕⠕⠍"


def asset_path(rel: str) -> Path:
    if rel == "logos/partners/ekushey":
        pdir = ASSETS_DIR / "logos" / "partners"
        for f in pdir.glob("*.png"):
            low = f.name.lower()
            if "berdo" not in low and "du-logo" not in low and "sightsavers" not in low:
                return f
        raise FileNotFoundError("Ekushey Padak transparent logo not found")
    p = ASSETS_DIR / rel
    if not p.exists():
        raise FileNotFoundError(f"Missing transparent asset: {p}")
    return p


def b64_img(rel: str, alt: str, cls: str = "", extra_attrs: str = "") -> str:
    p = asset_path(rel)
    b64 = base64.b64encode(p.read_bytes()).decode("ascii")
    cls_attr = f' class="{cls}"' if cls else ""
    ex = f" {extra_attrs}" if extra_attrs else ""
    return (
        f'<img src="data:image/png;base64,{b64}" '
        f'alt="{html_lib.escape(alt)}" data-asset="{html_lib.escape(p.name)}"{cls_attr}{ex}/>'
    )


def font_face_css() -> str:
    specs = [
        ("Noto Serif Ethiopic", "100 900", "NotoSerifEthiopic-Bold.ttf"),
        ("Noto Serif Ethiopic", 700, "NotoSerif-Bold.ttf"),
        ("Poppins", 400, "Poppins-Regular.ttf"),
        ("Poppins", 500, "Poppins-Medium.ttf"),
        ("Poppins", 600, "Poppins-SemiBold.ttf"),
        ("Poppins", 700, "Poppins-Bold.ttf"),
    ]
    blocks = []
    for fam, wt, fname in specs:
        fp = FONTS_DIR / fname
        if fp.exists():
            b64 = base64.b64encode(fp.read_bytes()).decode("ascii")
            blocks.append(
                f"@font-face {{ font-family: '{fam}'; font-weight: {wt}; font-style: normal; "
                f"src: url('data:font/ttf;base64,{b64}') format('truetype'); }}"
            )
    return "\n".join(blocks)


# Speaker notes synchronized to the FINAL 15-Slide Championship Order
SPEAKER_NOTES: dict[int, str] = {
    1: "0:00–0:22 | HOOK (No 'Hello my name is' fluff): Imagine walking into your national board exam—and instead of writing your own answer, you have to whisper every sentence to a stranger sitting beside you. That stranger writes your future. I'm Samin Yeasar from Bangladesh, and this is BrailleBridge.",
    2: "0:22–1:05 | THE PROBLEM: WHO estimates at least 2.2 billion people live with vision impairment; in South Asia alone, 11.94 million are blind. In Bangladesh, 92.96% of surveyed visually impaired students lack accessible study materials, 75.36% cite cost, and 91.55% face a shortage of trained teachers.",
    3: "1:05–1:45 | WHAT IS BRAILLEBRIDGE: Four steps—Press a familiar six-dot mechanical chord, Translate inside the ESP32 into English or Bangla, Send over Bluetooth LE or USB serial, and Read live on the teacher's offline desktop tabs. No cloud. No sighted-teacher Braille training required.",
    4: "1:45–2:30 | WHY IT BEATS ALTERNATIVES: Every commercial device nails one feature and misses the classroom. Perkins SMART costs $1,895 for one screen; Orbit Writer needs a separate phone; none support live multi-student classrooms or Bangla. For a 30-student exam hall, BrailleBridge costs $900 retail ($360 parts) vs. $56,850—63× cheaper.",
    5: "2:30–3:10 | HARDWARE CRAFT & $12 BOM: Built in Dhaka—180×80 mm ergonomic 7.1° wedge, silent linear Outemu Red switches, tool-free snap latches, and a hinged 4×AA battery hatch. Zero screws to service, $11.70 total verified parts BOM.",
    6: "3:10–3:55 | CORE FIRMWARE ENGINE: We retired our earlier 180 ms chord timer (~52 WPM cap). Production v2.1 runs 15 ms debounce and 0 ms release-commit—firing the instant fingers lift for 100+ WPM peak throughput, mapping 63 chords across 4 layers (252 outputs) in English, Bharati Bangla, digits, and math.",
    7: "3:55–4:25 | PRODUCTION PCB v4: Our 66×52 mm 2-layer Wiring Board v4 passes KiCad with 0 ERC, 0 DRC, and 0 pin-parity errors across 71 pins. Header JP1 selects 4×AA direct bypass or an onboard Pololu S9V11F5 buck-boost (3–16V), protected by dual 1N5819 Schottky diodes.",
    8: "4:25–5:40 | LIVE MULTI-ESP32 DEMO: Live on stage—BrailleBridge 2 and BrailleBridge 3 streaming simultaneously into BrailleBridge_v12.exe isolated student tabs over BLE NUS or 115200-baud USB serial. Zero cloud, instant teacher visibility, one computer for the entire exam hall.",
    9: "5:40–6:10 | OFFLINE SOFTWARE SUITE: Beyond Teacher View, BrailleBridge ships Learn Mode with 100–300% SAPI voice feedback and chord lookup, offline plain-text exports, a Kotlin/Compose Android companion (128 languages), and our solez.vercel.app Web Console.",
    10: "6:10–6:50 | FIELD VALIDATION: Field-tested at BERDO in Mirpur with founder Md. Saidul Huq (2026 Independence Award & 2023 Ekushey Padak laureate organization) and benchmarked with blind students at Dhaka University's Central Library Resource Centre, co-sponsored by Sightsavers. Their feedback drove silent switches, the tool-free hatch, and our zero-wait engine.",
    11: "6:50–7:30 | BUY-TO-GIVE BUSINESS MODEL: City schools pay $30 retail; after $15 landed cost, 70% of the $15 surplus ($10.50) goes into a ring-fenced NGO Impact Fund and 30% ($4.50) sustains the team. Every 1.9 paid devices funds 1 free rural unit ($20 landed + training). Sponsor-a-Classroom delivers 10 units at $200 with zero margin.",
    12: "7:30–8:05 | 22-COUNTRY ASIA-PACIFIC SCALE: Across 22 APAC economies, 210.9 million people live with blindness or MSVI (IAPB/GBD 2020). Because our firmware is dictionary-driven, adapting to Hindi, Indonesian, Malay, Vietnamese, or Thai requires editing one UTF-8 array—zero PCB redesign.",
    13: "8:05–8:40 | EXECUTION & OPEN-CORE IP: Disciplined three-phase rollout—Months 0–3 PCB v4 pilots & certified Bangla audit, Months 4–12 Tier-1 APAC NGO distribution, Year 2–3 regional scale & BB2 miniaturization. Hardware and firmware stay Apache 2.0 open-core so rural schools never face vendor lock-in; trust lives in our audited Impact Fund and planned DPDT trademark.",
    14: "8:40–9:05 | WHAT'S NEXT — BRAILLEBRIDGE 2 (HONEST R&D): Refreshable full-page Braille displays cost thousands because they put one piezo under every dot—6,000 actuators for a 40×25 page. BB2 uses passive friction-held pins with 0 mW holding power so cost follows a shared writer, not the dots. Mini V0 (3.6× scale, 5 actuators, 36 pins) is bench-assembled and PC-verified; 1× miniaturization and the 40×25 tablet remain early R&D.",
    15: "9:05–9:20 | CLOSING (EXACT 2 SENTENCES): A blind student should never have to whisper their exam answers to a stranger when private Braille writing costs $30 instead of $1,895. Let's put a BrailleBridge on every blind student's desk—thank you.",
}

BACKUP_NOTES: dict[int, str] = {
    1: "Backup A1: Full BB1 Wiring Board v4 71-pin & power verification sheet.",
    2: "Backup A2: 6-bit chording math, 51 Hamming-1 pairs, and legacy 180 ms vs. v2.1 0 ms release-commit.",
    3: "Backup A3: 22-country Asia-Pacific rollout tiers linked to live Excel workbook.",
    4: "Backup A4: Full 3-year Buy-to-Give P&L planning assumptions & package pricing.",
    5: "Backup A5: Multi-ESP32 RelayManager, BleManager, USB 115200 serial, stream sanitizer & exam privacy.",
    6: "Backup A6: BB2 Mini V0 exploded CAD, passive pin cross-section, 40×25 cutaway & honest open R&D items.",
    7: "Backup A7: BERDO & Dhaka University/Sightsavers institutional evidence & certified Bangla Braille audit roadmap.",
}


# ---------------------------------------------------------------------------
# HTML HELPERS (Architectural Graph-Paper + Decorative Catches)
# ---------------------------------------------------------------------------

def _stamp_html(val: str) -> str:
    low = val.strip().lower()
    cls = "stamp-orange" if low in ("yes", "partly", "1 student", "live", "early r&d") else "stamp-navy"
    return f'<span class="stamp {cls}" data-role="badge">{html_lib.escape(val)}</span>'


def _corner_badge_html(num: str, orange: bool = False) -> str:
    cls = "cbadge cbadge-orange" if orange else "cbadge"
    return (
        f'<div class="{cls}" data-role="badge">'
        f'<span class="cb tl"></span><span class="cb tr"></span>'
        f'<span class="cb bl"></span><span class="cb br"></span>'
        f'<span class="cb-num">{num}</span>'
        f'</div>'
    )


def _frame_ticks() -> str:
    return '<span class="ft tl"></span><span class="ft tr"></span><span class="ft bl"></span><span class="ft br"></span>'


def _header_html(kicker: str, title: str, ghost_num: str, dark: bool = False) -> str:
    logo = "logos/logo-mark-white.png" if dark else "logos/logo-braille.png"
    logo_cls = "hdr-logo-sm" if dark else "hdr-logo"
    rail_cls = "edge-rail rail-orange" if dark else "edge-rail rail-navy"
    ghost_cls = "ghost-num ghost-dark" if dark else "ghost-num ghost-light"
    return f"""
    <div class="{rail_cls}"></div>
    <div class="{ghost_cls}" data-role="badge">{html_lib.escape(ghost_num)}</div>
    <div class="slide-hdr">
      <div class="hdr-left">
        <div class="kicker" data-role="kicker"><span class="k-dot"></span>{html_lib.escape(kicker)}</div>
        <h1 class="headline" data-role="title">{html_lib.escape(title)}</h1>
      </div>
      {b64_img(logo, "BrailleBridge Official Logo", logo_cls)}
    </div>"""


def _footer_html(source: str, num_label: str, dark: bool = False) -> str:
    return f"""
    <div class="slide-ftr slide-footer {'ftr-dark' if dark else ''}" data-role="footer">
      <span class="src">{html_lib.escape(source)}</span>
      <span class="pnum">{html_lib.escape(num_label)}</span>
    </div>"""


def build_main_html_slides() -> list[dict[str, Any]]:
    slides: list[dict[str, Any]] = []

    def add(num: int, surface: str, inner: str) -> None:
        slides.append({"num": num, "role": "main", "surface": surface, "inner": inner})

    # ------------------------------------------------------------------
    # SLIDE 1: BOLD PATCHWORK BRIDGE ORANGE / LIGHT PAPER SPLIT COVER
    # ------------------------------------------------------------------
    add(1, "split-cover", f"""
    <div class="cover-split">
      <div class="cover-orange grid-orange-pw">
        <div class="cover-top-bar">
          <span class="cover-top-tag" data-role="kicker">APICTA INTERNATIONAL CHAMPIONSHIP</span>
          {b64_img("decor/braille_matrix_orange.png", "Decorative Braille Matrix", "cover-motif")}
        </div>
        <div class="cover-brand-wrap">
          {b64_img("logos/logo-braille-on-orange.png", "BrailleBridge Official Logo", "cover-main-logo")}
        </div>
        <h1 class="cover-h1" data-role="title">Braille Shouldn&rsquo;t<br>Cost $1,895.</h1>
        <p class="cover-sub">A $30 mechanical Braille keyboard &amp; live multi-student classroom bridge.</p>
        <div class="cover-braille-foot">
          <div class="cover-quote">&ldquo;Where Braille Meets the Digital Classroom&rdquo;</div>
          <div class="braille-dots" data-role="diagram-label">{BRAILLE_TAGLINE}</div>
        </div>
      </div>
      <div class="cover-right grid-light-pw">
        <div class="cover-stage-frame">
          {_frame_ticks()}
          <span class="frame-tag" data-role="diagram-label">BB1 PRODUCTION HARDWARE</span>
          {b64_img("bb1/hero-device.png", "BrailleBridge BB1 Production Keyboard", "cover-device-img")}
          <div class="cap-center" data-role="diagram-label">6-Dot Perkins Layout &middot; Outemu Red &middot; ESP32 BLE + USB</div>
        </div>
        <div class="cover-stats-row">
          <div class="naked-stat"><div class="ns-val">~$12</div><div class="ns-lbl" data-role="diagram-label">Parts BOM</div></div>
          <div class="naked-stat"><div class="ns-val">$30</div><div class="ns-lbl" data-role="diagram-label">Retail List</div></div>
          <div class="naked-stat"><div class="ns-val">100+</div><div class="ns-lbl" data-role="diagram-label">Peak WPM</div></div>
        </div>
        <div class="cover-meta-foot" data-role="footer">
          <span>Samin Yeasar &middot; Solez-ai &middot; Bangladesh</span>
          <strong>01 / 15</strong>
        </div>
      </div>
    </div>""")

    # ------------------------------------------------------------------
    # SLIDE 2: THE PROBLEM (Asymmetric Deep Navy Story Sidebar + Paper Stats)
    # ------------------------------------------------------------------
    add(2, "split-sidebar", f"""
    <div class="asplit-wrap">
      <div class="asplit-navy grid-navy-pw">
        <div class="kicker" data-role="kicker"><span class="k-dot"></span>01 &middot; THE PROBLEM</div>
        <h2 class="side-serif" data-role="title">A stranger writes<br>their exam.</h2>
        <div class="side-rule"></div>
        <p class="side-copy">Most blind students still dictate exam answers aloud to a sighted scribe.</p>
        <p class="side-copy mt-10">Privacy, pace, and accuracy belong to someone else&mdash;and embossed Braille cannot be graded by teachers who do not read it.</p>
        <div class="side-bottom">
          {b64_img("decor/braille_matrix_white.png", "Tactile Braille Pattern", "side-motif")}
          <div class="side-stat-pill" data-role="diagram-label">
            <span class="ssp-big">11.94M</span>
            <span class="ssp-sub">blind in South Asia &middot; <strong>$411B</strong> annual global loss</span>
          </div>
        </div>
      </div>
      <div class="asplit-main grid-light">
        <div class="asplit-top">
          <h1 class="headline-sm" data-role="title">2.2B Vision Impaired. Under 10% Read Braille.</h1>
          {b64_img("logos/logo-braille.png", "BrailleBridge Official Logo", "hdr-logo")}
        </div>
        <div class="stat-grid-2x2">
          <div class="arch-stat-box">
            {_frame_ticks()}
            <div class="bs-num">92.96%</div>
            <div class="bs-title">Lack study materials</div>
            <div class="bs-cap" data-role="diagram-label">Surveyed visually impaired students in Bangladesh</div>
          </div>
          <div class="arch-stat-box">
            {_frame_ticks()}
            <div class="bs-num">75.36%</div>
            <div class="bs-title">Cost barrier</div>
            <div class="bs-cap" data-role="diagram-label">Cite assistive hardware price as primary blocker</div>
          </div>
          <div class="arch-stat-box">
            {_frame_ticks()}
            <div class="bs-num">91.55%</div>
            <div class="bs-title">No trained teacher</div>
            <div class="bs-cap" data-role="diagram-label">Severe shortage of Braille-literate educators</div>
          </div>
          <div class="arch-stat-box arch-stat-accent">
            {_frame_ticks()}
            <div class="bs-num">&ge;2.2B</div>
            <div class="bs-title">Vision impaired globally</div>
            <div class="bs-cap" data-role="diagram-label">4&times; higher prevalence in low- &amp; middle-income nations</div>
          </div>
        </div>
        {_footer_html("Sources: WHO (2026); GBD 2020 / VLEG (PMC7820390); NFB (2009); The Business Standard / BBS-UNICEF (Apr 2025).", "02 / 15")}
      </div>
    </div>""")

    # ------------------------------------------------------------------
    # SLIDE 3: WHAT IS BRAILLEBRIDGE (01-04 Badges + Illustrated Flow Strip)
    # ------------------------------------------------------------------
    add(3, "grid-light", f"""
    {_header_html("02 · The Solution", "What is BrailleBridge", "02")}
    <div class="two-col-50 mt-4">
      <div class="steps-col">
        <div class="step-row">
          {_corner_badge_html("01")}
          <div><div class="st-title">Press</div><div class="st-desc">Six-dot tactile chord on silent Outemu Red mechanical keys.</div></div>
        </div>
        <div class="step-row step-indent">
          <div><div class="st-title al-r">Translate</div><div class="st-desc al-r">ESP32 decodes English &amp; Bharati Bangla on release&mdash;0 ms wait.</div></div>
          {_corner_badge_html("02", orange=True)}
        </div>
        <div class="step-row">
          {_corner_badge_html("03")}
          <div><div class="st-title">Send</div><div class="st-desc">Compact chord packets stream over Bluetooth LE NUS or USB serial.</div></div>
        </div>
        <div class="step-row step-indent">
          <div><div class="st-title al-r">Read</div><div class="st-desc al-r">Teacher sees live plain-text student tabs&mdash;no Braille training needed.</div></div>
          {_corner_badge_html("04", orange=True)}
        </div>
      </div>
      <div class="visual-col">
        <div class="bp-frame">
          {_frame_ticks()}
          <span class="frame-tag" data-role="diagram-label">TWO LANGUAGES · ONE DEVICE</span>
          {b64_img("bb1/device-top-refined.png", "BrailleBridge BB1 Top Six-Dot Key Layout", "img-hero-med")}
          <div class="biling-pill" data-role="diagram-label"><strong>Dots 4+5+6</strong> switches English (Grade 1) &harr; Bangla (Bharati)</div>
        </div>
      </div>
    </div>
    <div class="flow-ribbon" data-role="diagram-label">
      <div class="fr-node"><span class="fr-num">01</span> 8 Mechanical Keys</div>
      <div class="fr-arr">&rarr;</div>
      <div class="fr-node"><span class="fr-num">02</span> ESP32 6-Bit Engine</div>
      <div class="fr-arr">&rarr;</div>
      <div class="fr-node"><span class="fr-num">03</span> BLE NUS / USB 115200</div>
      <div class="fr-arr">&rarr;</div>
      <div class="fr-node fr-node-hi"><span class="fr-num">04</span> Multi-Student Teacher Screen</div>
    </div>
    {_footer_html("Source: BrailleBridge Production v2.1 Firmware & BrailleBridge_v12.exe Offline Desktop Suite.", "03 / 15")}""")

    # ------------------------------------------------------------------
    # SLIDE 4: WHY IT BEATS ALTERNATIVES (YES/NO Stamps + Navy Scenario Panel)
    # ------------------------------------------------------------------
    add(4, "grid-light", f"""
    {_header_html("03 · Competitive Edge", "Why it beats the alternatives", "03")}
    <div class="two-col-62">
      <div>
        <table class="comp-tbl">
          <thead>
            <tr><th>Device</th><th>Price</th><th class="al-c">Teacher View</th><th class="al-c">Class View</th><th class="al-c">Bangla</th></tr>
          </thead>
          <tbody>
            <tr><td><strong>Perkins SMART</strong></td><td class="bold-num">$1,895</td><td class="al-c">{_stamp_html("1 student")}</td><td class="al-c">{_stamp_html("NO")}</td><td class="al-c">{_stamp_html("NO")}</td></tr>
            <tr><td><strong>Orbit Writer</strong></td><td class="bold-num">$149*</td><td class="al-c">{_stamp_html("PARTLY")}</td><td class="al-c">{_stamp_html("NO")}</td><td class="al-c">{_stamp_html("NO")}</td></tr>
            <tr><td><strong>Mantis Q40</strong></td><td class="bold-num">$1,995+</td><td class="al-c">{_stamp_html("NO")}</td><td class="al-c">{_stamp_html("NO")}</td><td class="al-c">{_stamp_html("NO")}</td></tr>
            <tr><td><strong>Perkins Classic</strong></td><td class="bold-num">$810</td><td class="al-c">{_stamp_html("NO")}</td><td class="al-c">{_stamp_html("NO")}</td><td class="al-c">{_stamp_html("NO")}</td></tr>
            <tr class="row-bb"><td><strong>BrailleBridge 1</strong></td><td class="bold-num orange">$30 (~$12 BOM)</td><td class="al-c">{_stamp_html("YES")}</td><td class="al-c">{_stamp_html("YES")}</td><td class="al-c">{_stamp_html("YES")}</td></tr>
          </tbody>
        </table>
        <div class="six-strip mt-12" data-role="diagram-label">
          <span class="six-item"><span class="o-dot"></span>Real 6-key Braille</span>
          <span class="six-item"><span class="o-dot"></span>No student phone</span>
          <span class="six-item"><span class="o-dot"></span>Offline exam mode</span>
          <span class="six-item"><span class="o-dot"></span>Apache 2.0 repairable</span>
        </div>
        <div class="footnote-sm" data-role="diagram-label">*Orbit Writer requires a separate smartphone or computer for visual output.</div>
      </div>
      <div class="navy-callout grid-navy-pw">
        {_frame_ticks()}
        <div class="kicker-sm" data-role="diagram-label">SCENARIO &middot; ONE EXAM HALL</div>
        <div class="nc-title">30 Blind Students</div>
        <div class="nc-big">63&times;</div>
        <div class="nc-sub">Cheaper than Perkins SMART</div>
        <div class="nc-rule"></div>
        <div class="nc-row" data-role="diagram-label"><span>30&times; Perkins SMART</span><strong>$56,850</strong></div>
        <div class="nc-row" data-role="diagram-label"><span>30&times; BrailleBridge (retail)</span><strong class="orange">$900</strong></div>
        <div class="nc-row" data-role="diagram-label"><span>30&times; BrailleBridge (parts)</span><strong class="orange">$360</strong></div>
        {b64_img("decor/braille_matrix_white.png", "Decorative Braille Motif", "nc-motif")}
      </div>
    </div>
    {_footer_html("Sources: BrailleBridge BOM (2026); published list prices (Perkins, Orbit Research, APH/HumanWare).", "04 / 15")}""")

    # ------------------------------------------------------------------
    # SLIDE 5: HARDWARE CRAFT & $12 BOM (Blueprint Framed Dual Renders + Repair Cards)
    # ------------------------------------------------------------------
    add(5, "grid-light", f"""
    {_header_html("04 · Hardware Craft", "180 × 80 mm Wedge. Zero Screws to Service.", "04")}
    <div class="two-col-56">
      <div class="bp-frame bp-tall">
        {_frame_ticks()}
        <div class="dim-pills" data-role="diagram-label">
          <span class="dim-pill">180 &times; 80 mm</span>
          <span class="dim-pill">7.1&deg; Wedge</span>
          <span class="dim-pill dim-orange">Zero Screws</span>
        </div>
        <div class="dual-img-stack">
          {b64_img("bb1/shot-02-angle-wedge.png", "BB1 Ergonomic 7.1 Degree Wedge Profile", "img-hw-top")}
          {b64_img("bb1/shot-09-bottom-bay.png", "BB1 Tool-Free Hinged 4xAA Battery Hatch", "img-hw-bot")}
        </div>
      </div>
      <div class="specs-col">
        <div class="subhead-ul">Verified Parts BOM (~$12 USD)</div>
        <table class="hair-tbl mt-8">
          <tbody>
            <tr><td>ESP32 DevKit (38-pin Wi-Fi + BLE)</td><td class="num-r">$5.00</td></tr>
            <tr><td>8&times; Outemu Red linear switches</td><td class="num-r">$3.00</td></tr>
            <tr><td>3D-printed keycaps &amp; PLA shell</td><td class="num-r">$2.20</td></tr>
            <tr><td>BB1 v4 PCB, 1N5819 diodes &amp; headers</td><td class="num-r">$1.50</td></tr>
            <tr class="row-total"><td><strong>Total Verified Parts BOM</strong></td><td class="num-r orange"><strong>$11.70</strong></td></tr>
          </tbody>
        </table>
        <div class="repair-grid mt-14" data-role="diagram-label">
          <div class="rep-card"><strong>Tool-Free Shell</strong><span>Snap-fit housing opens in seconds</span></div>
          <div class="rep-card"><strong>Silent Switches</strong><span>45g linear Outemu Red for quiet exams</span></div>
          <div class="rep-card"><strong>Hinged 4&times;AA Bay</strong><span>Local batteries; optional 3&ndash;16V buck-boost</span></div>
        </div>
      </div>
    </div>
    {_footer_html("Source: BrailleBridge BB1 CAD & Verified $11.70 Parts BOM (canonical_specs.json, 2026).", "05 / 15")}""")

    # ------------------------------------------------------------------
    # SLIDE 6: CORE FIRMWARE ENGINE (Deep Midnight Navy Patchwork Grid!)
    # ------------------------------------------------------------------
    add(6, "grid-navy-pw", f"""
    {_header_html("05 · Core Firmware", "0 ms Wait · 100+ WPM · Bilingual", "05", dark=True)}
    <div class="stat-strip-4 dark-strip mt-6">
      <div class="dark-kpi"><div class="bs-num">15 ms</div><div class="bs-cap light-cap" data-role="diagram-label">Per-key debounce</div></div>
      <div class="dark-kpi"><div class="bs-num">0 ms</div><div class="bs-cap light-cap" data-role="diagram-label">Wait window</div></div>
      <div class="dark-kpi"><div class="bs-num">252</div><div class="bs-cap light-cap" data-role="diagram-label">Mapped outputs</div></div>
      <div class="dark-kpi"><div class="bs-num">100+</div><div class="bs-cap light-cap" data-role="diagram-label">Peak WPM</div></div>
    </div>
    <div class="dark-flow-line" data-role="diagram-label">
      <div class="df-node"><div class="df-k">01 · INPUT</div><div class="df-v">6 Dots + Space + Shift</div></div>
      <div class="df-arrow">&rarr;</div>
      <div class="df-node"><div class="df-k">02 · ENGINE</div><div class="df-v">Decode-on-Release Commit</div></div>
      <div class="df-arrow">&rarr;</div>
      <div class="df-node"><div class="df-k">03 · DICTIONARY</div><div class="df-v">63 Chords &times; 4 Layers</div></div>
      <div class="df-arrow">&rarr;</div>
      <div class="df-node"><div class="df-k">04 · OUTPUT</div><div class="df-v">BLE HID + NUS + USB</div></div>
    </div>
    <div class="two-col-50 mt-14">
      <div class="dark-panel">
        {_frame_ticks()}
        <div class="dp-kicker" data-role="diagram-label">SPEED BREAKTHROUGH</div>
        <div class="dp-title">Retired 180 ms Timer &rarr; Instant Commit</div>
        <p class="dp-body">Legacy 180 ms timer (~52 WPM cap) split slow fingers and blocked fast bursts. v2.1 fires on key release with a 5 s stuck-key guard.</p>
      </div>
      <div class="dark-panel">
        {_frame_ticks()}
        <div class="dp-kicker" data-role="diagram-label">DICTIONARY-DRIVEN ARCHITECTURE</div>
        <div class="dp-title">One Struct Runs Every Language</div>
        <p class="dp-body">Four live layers: English, Bharati Bangla (52 entries), Shift digits/math, and 10 Bangla vowel matras&mdash;zero firmware rewrite per script.</p>
      </div>
    </div>
    {_footer_html("Source: braile/braile.ino v2.1 (2026-11-20) & BBKeyboard.cpp; Apache 2.0 Open-Core.", "06 / 15", dark=True)}""")

    # ------------------------------------------------------------------
    # SLIDE 7: PRODUCTION PCB V4 (Blueprint Frame + Full Verified Spec Sheet)
    # ------------------------------------------------------------------
    add(7, "grid-light", f"""
    {_header_html("06 · Production PCB v4", "71 Pins, 0 DRC Errors — Ready for Scale", "06")}
    <div class="two-col-52">
      <div class="bp-frame bp-tall kicad-stage">
        {_frame_ticks()}
        <span class="frame-tag frame-tag-kicad" data-role="diagram-label">KICAD 10 VERIFIED · JLCPCB GERBERS READY</span>
        <div class="pcb-pair">
          <div class="img-slot">
            {b64_img("pcb/view_iso_3d.png", "BB1 Wiring Board v4 3D Isometric", "img-pcb")}
            <div class="cap-dark" data-role="diagram-label">2-Layer FR-4 &middot; 66 &times; 52 &times; 1.2 mm</div>
          </div>
          <div class="img-slot">
            {b64_img("pcb/view_esp32_3d.png", "BB1 v4 Assembled ESP32 and Pololu S9V11F5", "img-pcb")}
            <div class="cap-dark" data-role="diagram-label">38-pin ESP32 + Pololu S9V11F5</div>
          </div>
        </div>
        <div class="pcb-badge-row pcb-badge-dark" data-role="diagram-label">
          <span>J2.19 = VIN</span><span>31 Vias (27 GND)</span><span>15 Nets</span><span>HASL Lead-Free</span>
        </div>
      </div>
      <div class="specs-col">
        <div class="naked-row-2">
          <div class="arch-kpi-sm"><div class="bs-num">0</div><div class="bs-cap" data-role="diagram-label">ERC / DRC / Parity Errors</div></div>
          <div class="arch-kpi-sm"><div class="bs-num">3&ndash;16V</div><div class="bs-cap" data-role="diagram-label">JP1 Universal Input</div></div>
        </div>
        <table class="hair-tbl mt-12">
          <thead><tr><th>Subsystem</th><th>Verified v4 Specification</th></tr></thead>
          <tbody>
            <tr><td><strong>Mode A (JP1 1&ndash;2)</strong></td><td>4&times;AA direct bypass (max 6.5 V)</td></tr>
            <tr><td><strong>Mode B (JP1 2&ndash;3)</strong></td><td>J5 Pololu S9V11F5 (3&ndash;16 V &rarr; 5 V / 1.5 A)</td></tr>
            <tr><td><strong>Protection</strong></td><td>Dual 1N5819 (reverse-battery + USB back-feed)</td></tr>
            <tr><td><strong>Switch GPIOs</strong></td><td>D1=14, D2=12*, D3=13, D4=27, D5=26, D6=25, SP=33, SH=32</td></tr>
            <tr><td><strong>Manufacturing</strong></td><td>2-layer JLCPCB Gerbers, Drill, BOM &amp; STEP complete</td></tr>
          </tbody>
        </table>
      </div>
    </div>
    {_footer_html("Source: hardware/bb1_wiring_board_v4/FINAL_REPORT_v4.md & bb1_wiring_board_v4_pins.csv.", "07 / 15")}""")

    # ------------------------------------------------------------------
    # SLIDE 8: LIVE CLASSROOM & EXAM MODE (Teacher UI + Cost Chart + Navy Live Bar)
    # ------------------------------------------------------------------
    add(8, "grid-light", f"""
    {_header_html("07 · Live Classroom Demo", "One Exam Hall: 30 Students for $900 vs. $56,850", "07")}
    <div class="two-col-52">
      <div class="bp-frame">
        {_frame_ticks()}
        <span class="frame-tag" data-role="diagram-label">OFFLINE DESKTOP · BRAILLEBRIDGE_V12.EXE</span>
        {b64_img("desktop/light_teacher.png", "BrailleBridge_v12.exe Teacher View Multi-Student Document Tabs", "img-desktop")}
        <div class="cap-center" data-role="diagram-label">Isolated per-student document tabs &middot; BLE NUS or 115200-baud USB Serial</div>
      </div>
      <div class="specs-col">
        {b64_img("charts/chart_class30_cost.png", "30-Student Classroom Cost Comparison", "img-chart")}
        <div class="live-navy-card mt-10">
          <div class="lnc-top">{_stamp_html("LIVE")} <span class="lnc-head">Multi-ESP32 Parallel Classroom Demo</span></div>
          <p class="lnc-body"><strong>BrailleBridge 2</strong> &amp; <strong>BrailleBridge 3</strong> stream concurrently into isolated tabs&mdash;zero cloud, local export, silent exam typing.</p>
        </div>
      </div>
    </div>
    {_footer_html("Sources: braille-desktop/relay.py & BrailleBridge_v12.exe; 30 × $1,895 Perkins SMART = $56,850.", "08 / 15")}""")

    # ------------------------------------------------------------------
    # SLIDE 9: SOFTWARE ECOSYSTEM (Dual Framed UI + 3-Platform Strip)
    # ------------------------------------------------------------------
    add(9, "grid-light", f"""
    {_header_html("08 · Software Suite", "Offline Desktop, Android & Web Console", "08")}
    <div class="two-col-50">
      <div class="bp-frame">
        {_frame_ticks()}
        <span class="frame-tag" data-role="diagram-label">LEARN MODE · FREEPLAY &amp; CHORD LOOKUP</span>
        {b64_img("desktop/light_learn.png", "BrailleBridge Learn Mode Freeplay and Chord Lookup", "img-desktop-sm")}
      </div>
      <div class="bp-frame">
        {_frame_ticks()}
        <span class="frame-tag" data-role="diagram-label">OFFLINE EXPORTS · DOCUMENT READER</span>
        {b64_img("desktop/light_exports.png", "BrailleBridge Offline Exports Document Reader", "img-desktop-sm")}
      </div>
    </div>
    <div class="plat-strip mt-14" data-role="diagram-label">
      <div class="plat-card">
        <div class="pc-k">WINDOWS DESKTOP</div>
        <div class="pc-t">BrailleBridge_v12.exe</div>
        <div class="pc-d">Multi-student tabs, 100&ndash;300% SAPI voice boost &amp; offline .txt export.</div>
      </div>
      <div class="plat-card">
        <div class="pc-k">ANDROID COMPANION</div>
        <div class="pc-t">Kotlin / Jetpack Compose</div>
        <div class="pc-d">BLE NUS pairing, live typing &amp; offline 128-language translation.</div>
      </div>
      <div class="plat-card plat-card-orange">
        <div class="pc-k">WEB CONSOLE</div>
        <div class="pc-t">solez.vercel.app</div>
        <div class="pc-d">Zero-install Chrome Web Serial / Web Bluetooth teacher console.</div>
      </div>
    </div>
    {_footer_html("Source: braille-desktop/main.py, Android Companion (Kotlin/Compose) & solez.vercel.app Web Console.", "09 / 15")}""")

    # ------------------------------------------------------------------
    # SLIDE 10: DEDICATED FIELD VALIDATION (Partner Logos Isolated Here + Insight Bar)
    # ------------------------------------------------------------------
    add(10, "grid-light", f"""
    {_header_html("09 · Field Validation", "Field-Tested with BERDO & Dhaka University", "09")}
    <div class="partner-logo-bar">
      {b64_img("logos/partners/berdo-new-logo-Z-1.png", "BERDO Official Logo", "p-logo-wide")}
      {b64_img("logos/partners/ekushey", "Ekushey Padak Award Emblem", "p-logo-sq")}
      {b64_img("logos/partners/du-logo.png", "Dhaka University Official Logo", "p-logo-sq")}
      {b64_img("logos/partners/sightsavers-logo.png", "Sightsavers Official Logo", "p-logo-wide")}
    </div>
    <div class="two-col-50 mt-12">
      <div class="dossier-card">
        {_frame_ticks()}
        <div class="subhead-ul">BERDO &mdash; Mirpur, Dhaka</div>
        <table class="hair-tbl mt-6">
          <tbody>
            <tr><td>Founded</td><td class="num-r">1991 &middot; Md. Saidul Huq</td></tr>
            <tr><td>National Honors</td><td class="num-r">2026 Independence &middot; 2023 Ekushey</td></tr>
            <tr><td>Braille Reach*</td><td class="num-r">15,118 students &middot; 2,012 trained</td></tr>
          </tbody>
        </table>
        <div class="yt-qr-row mt-8" data-role="diagram-label"><div class="qr-box">{b64_img("decor/qr_berdo_video.png", "Scan QR for BERDO Field Test Video", "qr-img")}</div><div class="yt-qr-col"><div class="qr-hint">SCAN QR OR CLICK TO WATCH VIDEO</div><a class="yt-btn" href="https://youtu.be/4cl6KOXK6Is" target="_blank" rel="noopener"><span class="yt-play">&#9654;</span> BERDO Field Test &middot; youtu.be/4cl6KOXK6Is</a></div></div>
      </div>
      <div class="dossier-card">
        {_frame_ticks()}
        <div class="subhead-ul">Dhaka University &amp; Sightsavers</div>
        <table class="hair-tbl mt-6">
          <tbody>
            <tr><td>Facility</td><td class="num-r">Central Library Resource Centre</td></tr>
            <tr><td>Co-Sponsored</td><td class="num-r">DU Library &amp; Sightsavers (Est. 2007)</td></tr>
            <tr><td>Validation</td><td class="num-r">Side-by-side vs. Perkins Brailler</td></tr>
          </tbody>
        </table>
        <div class="yt-qr-row mt-8" data-role="diagram-label"><div class="qr-box">{b64_img("decor/qr_du_video.png", "Scan QR for Dhaka University Field Test Video", "qr-img")}</div><div class="yt-qr-col"><div class="qr-hint">SCAN QR OR CLICK TO WATCH VIDEO</div><a class="yt-btn" href="https://youtu.be/cBVkKMnPTk8" target="_blank" rel="noopener"><span class="yt-play">&#9654;</span> DU &amp; Sightsavers &middot; youtu.be/cBVkKMnPTk8</a></div></div>
      </div>
    </div>
    <div class="field-insight-bar mt-12" data-role="diagram-label">
      <span class="fib-tag">WHAT FIELD TESTING CHANGED</span>
      <span><strong class="orange">1.</strong> Silent Outemu Red keys for quiet exams</span>
      <span><strong class="orange">2.</strong> Tool-free 4&times;AA hatch for rural servicing</span>
      <span><strong class="orange">3.</strong> 0 ms release-commit for fast Perkins writers</span>
    </div>
    {_footer_html("*BERDO organizational reports (youtu.be/4cl6KOXK6Is); DU benchmark with blind students (youtu.be/cBVkKMnPTk8).", "10 / 15")}""")

    # ------------------------------------------------------------------
    # SLIDE 11: BUY-TO-GIVE BUSINESS MODEL (Unit Econ + Chart + 4-Col P&L Bar)
    # ------------------------------------------------------------------
    add(11, "grid-light", f"""
    {_header_html("10 · Business Model", "$30 Retail Funds 1 Free Unit per 1.9 Sold", "10")}
    <div class="two-col-46">
      <div class="econ-col">
        <div class="subhead-ul">Where each $30 retail unit goes</div>
        <table class="hair-tbl mt-6">
          <tbody>
            <tr><td>Retail List Price</td><td class="num-r"><strong>$30.00</strong></td></tr>
            <tr><td>Landed Unit Cost (~$12 parts)</td><td class="num-r">&minus;$15.00</td></tr>
            <tr class="row-bb"><td><strong>Impact Fund (70% of surplus)</strong></td><td class="num-r orange"><strong>$10.50</strong></td></tr>
            <tr><td>Team Margin (30% of surplus)</td><td class="num-r">$4.50</td></tr>
            <tr><td>Sponsor a Classroom (10 units)</td><td class="num-r">$200 ($0 margin)</td></tr>
          </tbody>
        </table>
        <div class="orange-formula-bar mt-10" data-role="diagram-label">
          <strong>1.9 Paid = 1 Free Rural Unit</strong> &middot; Ring-fenced NGO fund covers $20 ($15 build + $5 logistics &amp; training)
        </div>
      </div>
      <div class="img-slot">
        {b64_img("charts/chart_buy_to_give_3yr.png", "3-Year Buy-to-Give Paid and Free Unit Scaling", "img-chart")}
      </div>
    </div>
    <div class="pnl-strip mt-10" data-role="diagram-label">
      <div class="pnl-item"><span class="pnl-v">7,500</span><span class="pnl-l">3-Yr Paid Units</span></div>
      <div class="pnl-item"><span class="pnl-v orange">3,543</span><span class="pnl-l">Free Rural Units</span></div>
      <div class="pnl-item"><span class="pnl-v">$213,750</span><span class="pnl-l">3-Yr Revenue ($28.50 ASP)</span></div>
      <div class="pnl-item"><span class="pnl-v orange">$70,875</span><span class="pnl-l">Ring-Fenced Impact Fund</span></div>
    </div>
    {_footer_html("Source: BrailleBridge Business Model (2026) — planning targets to be validated in supervised pilots.", "11 / 15")}""")

    # ------------------------------------------------------------------
    # SLIDE 12: ASIA-PACIFIC REGIONAL SCALE (KPIs + NEW APAC Bar Chart + Tiers)
    # ------------------------------------------------------------------
    add(12, "grid-light", f"""
    {_header_html("11 · Regional Scale", "210.9M Blind & MSVI Across 22 APAC Economies", "11")}
    <div class="stat-strip-3-box">
      <div class="kpi-line"><span class="bs-num-sm">210.9M</span><span class="kpi-lbl" data-role="diagram-label">APAC Blind + MSVI (GBD 2020)</span></div>
      <div class="kpi-line"><span class="bs-num-sm">22</span><span class="kpi-lbl" data-role="diagram-label">Mapped APAC Economies</span></div>
      <div class="kpi-line"><span class="bs-num-sm">1 Array</span><span class="kpi-lbl" data-role="diagram-label">UTF-8 Script Localization (Zero PCB Change)</span></div>
    </div>
    <div class="two-col-48 mt-10">
      <div class="bp-frame">
        {_frame_ticks()}
        {b64_img("charts/chart_apac_markets.png", "Top 8 APAC Blind and MSVI Markets Chart", "img-apac-chart")}
      </div>
      <div class="specs-col">
        <table class="hair-tbl tbl-compact">
          <thead><tr><th>Tier</th><th>Economies</th><th>Localization &amp; Channel</th></tr></thead>
          <tbody>
            <tr><td><strong class="orange">Tier 1 (Yr 1&ndash;2)</strong></td><td>BD, IN, ID, MY, PK</td><td>Bharati / Malay / Urdu UTF-8 tables &middot; Direct NGO &amp; blind-school packs</td></tr>
            <tr><td><strong>Tier 2 (Yr 2&ndash;3)</strong></td><td>VN, TH, PH, LK, NP, MM, KH, LA</td><td>Local 6-dot tables in 1 array &middot; Sponsor-a-Classroom ($200 / 10 units)</td></tr>
            <tr><td><strong>Tier 3 (Export)</strong></td><td>CN, HK, TW, SG, BN, JP, KR, AU, NZ</td><td>UEB / national Grade-1 retail ($30+) cross-subsidizes rural Impact Fund</td></tr>
          </tbody>
        </table>
        <div class="navy-mini-bar mt-10" data-role="diagram-label">
          <strong>Universal Power Ready:</strong> JP1 4&times;AA bypass for off-grid rural schools + J5 3&ndash;16V buck-boost for rechargeable packs.
        </div>
      </div>
    </div>
    {_footer_html("Sources: IAPB Vision Atlas / GBD 2020; World Bank (2025); HKSAR C&SD No. 63; WIPO Marrakesh Treaty.", "12 / 15")}""")

    # ------------------------------------------------------------------
    # SLIDE 13: EXECUTION ROADMAP & OPEN-CORE IP (BEFORE WHAT'S NEXT — RICH!)
    # ------------------------------------------------------------------
    add(13, "grid-light", f"""
    {_header_html("12 · Execution & IP", "Open-Core Hardware. Disciplined 3-Phase Rollout.", "12")}
    <div class="road-rail">
      <div class="rr-line"></div>
      <div class="road-grid">
        <div class="road-card">
          {_frame_ticks()}
          <div class="rc-top">{_corner_badge_html("01", orange=True)} <span class="rc-time" data-role="diagram-label">MONTHS 0&ndash;3</span></div>
          <div class="rc-title">Pilot &amp; Audit</div>
          <ul class="rc-list" data-role="diagram-label">
            <li>Batch-assemble PCB v4 for BERDO &amp; DU supervised pilots</li>
            <li>Certified Bangla Braille &amp; NCTB STEM symbol audit</li>
            <li>Publish speed, accuracy &amp; durability metrics</li>
          </ul>
        </div>
        <div class="road-card">
          {_frame_ticks()}
          <div class="rc-top">{_corner_badge_html("02")} <span class="rc-time" data-role="diagram-label">MONTHS 4&ndash;12</span></div>
          <div class="rc-title">Tier-1 APAC NGO Scale</div>
          <ul class="rc-list" data-role="diagram-label">
            <li>Deliver 500 paid + 236 Impact Fund units (Yr 1 target)</li>
            <li>Ship Hindi, Indonesian, Malay &amp; Urdu UTF-8 arrays</li>
            <li>Activate Sponsor-a-Classroom ($200 / 10 units) NGO packs</li>
          </ul>
        </div>
        <div class="road-card">
          {_frame_ticks()}
          <div class="rc-top">{_corner_badge_html("03")} <span class="rc-time" data-role="diagram-label">YEAR 2&ndash;3</span></div>
          <div class="rc-title">Regional Scale &amp; BB2 R&amp;D</div>
          <ul class="rc-list" data-role="diagram-label">
            <li>Scale to 7,362 Yr-3 units across Tier-2 &amp; Tier-3 export</li>
            <li>Complete Mini V0 endurance &amp; finger-force bench tests</li>
            <li>Partner on 1&times; UKAAF 2.5 mm pitch miniaturization</li>
          </ul>
        </div>
      </div>
    </div>
    <div class="ip-split mt-14" style="margin-top: 24px;">
      <div class="ip-box ip-navy">
        <div class="ip-k" data-role="diagram-label">OPEN-CORE MOAT (APACHE 2.0)</div>
        <div class="ip-t">Zero Vendor Lock-In for Rural Schools</div>
        <div class="ip-d" data-role="diagram-label">Open PCB Gerbers, STL shells &amp; firmware let local technicians repair keyboards with off-the-shelf ESP32 &amp; Outemu switches.</div>
      </div>
      <div class="ip-box ip-paper">
        <div class="ip-k orange" data-role="diagram-label">BRAND, TRUST &amp; GOVERNANCE</div>
        <div class="ip-t">Audited Impact &amp; Institutional Network</div>
        <div class="ip-d" data-role="diagram-label">DPDT trademark filing planned; ring-fenced NGO Impact Fund, teacher training playbooks &amp; verified BERDO/DU classroom credibility.</div>
      </div>
    </div>
    {_footer_html("Sources: BrailleBridge Business Model (2026), Research Paper (Apache 2.0) & BB1 PCB v4 Verification.", "13 / 15")}""")

    # ------------------------------------------------------------------
    # SLIDE 14: WHAT'S NEXT — BRAILLEBRIDGE 2 (Full Dark Navy Patchwork Masterpiece!)
    # ------------------------------------------------------------------
    add(14, "grid-navy-pw", f"""
    {_header_html("13 · What’s Next (R&D)", "BrailleBridge 2: a whole page of Braille", "13", dark=True)}
    <div class="two-col-50">
      <div class="bb2-left">
        <p class="bb2-thesis">Refreshable displays show one line and cost thousands. <strong>BB2 keeps every dot passive, held by friction</strong>&mdash;a shared writer lifts only what must rise, so <span class="orange">cost follows the writer, not the dots.</span></p>
        <div class="naked-row-2 mt-10">
          <div><div class="bs-num-bb2">1,000</div><div class="bs-cap light-cap" data-role="diagram-label">cells/page (6,000 dots)</div></div>
          <div><div class="bs-num-bb2">5</div><div class="bs-cap light-cap" data-role="diagram-label">actuators (Mini V0 working)</div></div>
        </div>
        <div class="bb2-chart-wrap mt-6">
          {b64_img("charts/chart_bb2_actuators.png", "BB2 Actuator Reduction vs Conventional 6000-Actuator Display", "img-bb2-chart")}
        </div>
        <div class="bb2-bullets mt-6" data-role="diagram-label">
          <div><span class="o-dot"></span><strong>0 mW holding power</strong> &mdash; pages stay raised through load-shedding</div>
          <div><span class="o-dot"></span><strong>10 one-press book slots</strong> &amp; offline local Wi-Fi library (concept)</div>
        </div>
      </div>
      <div class="bb2-right">
        <div class="bb2-stage-pill" data-role="diagram-label">{_stamp_html("EARLY R&D")} <span>Mini V0 (3.6&times;) Bench-Verified &middot; 1&times; Tablet Unbuilt Concept</span></div>
        <div class="bb2-hero-frame">
          {_frame_ticks()}
          {b64_img("bb2/bb2_tablet_hero.png", "BB2 40x25 Full-Page Tablet 3D Concept", "img-bb2-hero")}
        </div>
        <div class="bb2-dual-insets">
          <div class="bb2-inset">
            {b64_img("bb2/bb2_miniv0_bridge_top.png", "BB2 Mini V0 6x1 Top CAD View", "img-bb2-mini")}
            <div class="cap-dark" data-role="diagram-label">Mini V0 6&times;1 CAD (36 pins)</div>
          </div>
          <div class="bb2-inset">
            {b64_img("bb2/bb2_pin_cross_section.png", "BB2 Passive Friction Pin Cross-Section", "img-bb2-mini")}
            <div class="cap-dark" data-role="diagram-label">Friction-Held Pin Cross-Section</div>
          </div>
        </div>
      </div>
    </div>
    {_footer_html("Honest R&D Stage: Mini V0 (3.6× scale, 5 actuators, ~$17–$25 parts) bench-assembled & PC-verified; 1× pitch & 40×25 tablet remain R&D.", "14 / 15", dark=True)}""")

    # ------------------------------------------------------------------
    # SLIDE 15: SIGNATURE BRIDGE ORANGE PATCHWORK CLOSING
    # ------------------------------------------------------------------
    add(15, "grid-orange-pw", f"""
    <div class="close-wrap">
      <div class="close-top">
        <span class="close-tag" data-role="kicker">THANK YOU &middot; QUESTIONS WELCOME</span>
        {b64_img("decor/braille_matrix_orange.png", "Decorative Braille Matrix", "close-motif")}
        <span class="close-num" data-role="footer">15 / 15</span>
      </div>
      <div class="close-center">
        {b64_img("logos/logo-braille-on-orange.png", "BrailleBridge Official Logo", "close-logo")}
        <h1 class="close-h1" data-role="title">Let&rsquo;s put one on every<br>blind student&rsquo;s desk.</h1>
        <p class="close-sub">Private Braille exams for $30&mdash;not $1,895.</p>
      </div>
      <div class="close-foot">
        <div class="close-quote">&ldquo;Where Braille Meets the Digital Classroom&rdquo;</div>
        <div class="braille-dots-lg" data-role="diagram-label">{BRAILLE_TAGLINE}</div>
        <div class="close-contact" data-role="footer">Samin Yeasar &nbsp;&middot;&nbsp; Solez-ai &nbsp;&middot;&nbsp; <a class="close-link" href="https://braile-bridge.vercel.app" target="_blank">braile-bridge.vercel.app</a> &nbsp;&middot;&nbsp; <a class="close-link" href="https://github.com/Solez-ai/braille.bridge" target="_blank">github.com/Solez-ai/braille.bridge</a></div>
      </div>
    </div>""")

    return slides


def build_backup_html_slides() -> list[dict[str, Any]]:
    """7 Standalone Q&A Backup Slides (A1-A7) for rapid judge deep-dives."""
    slides: list[dict[str, Any]] = []

    def add(num: int, surface: str, inner: str) -> None:
        slides.append({"num": num, "role": "appendix", "surface": surface, "inner": inner})

    # A1
    add(1, "grid-light", f"""
    {_header_html("Q&A Backup A1 · Hardware Verification", "BB1 Wiring Board v4: 71-Pin Spec & Power", "A1")}
    <div class="two-col-50">
      <div class="bp-frame kicad-stage">
        {_frame_ticks()}
        {b64_img("pcb/view_top_2d.png", "BB1 Wiring Board v4 2D Top Copper and Silkscreen", "img-a-big")}
        <div class="cap-dark" data-role="diagram-label">66.0 &times; 52.0 &times; 1.2 mm &middot; 2-Layer FR-4 &middot; HASL Lead-Free</div>
      </div>
      <div>
        <table class="hair-tbl">
          <thead><tr><th>Parameter</th><th>Verified Value</th></tr></thead>
          <tbody>
            <tr><td>ERC / DRC / Parity</td><td><strong>0 / 0 / 0</strong> (0 ignored)</td></tr>
            <tr><td>Pins / Nets / Vias</td><td>71 pins &middot; 15 nets &middot; 31 vias (27 GND)</td></tr>
            <tr><td>ESP32 Power Pin</td><td><strong>J2.19 = VIN</strong> (via D1 1N5819)</td></tr>
            <tr><td>Switch GPIOs</td><td>D1=14, D2=12*, D3=13, D4=27, D5=26, D6=25, SP=33, SH=32</td></tr>
            <tr><td>Mode A (JP1 1&ndash;2)</td><td>4&times;AA direct bypass (max 6.5 V)</td></tr>
            <tr><td>Mode B (JP1 2&ndash;3)</td><td>J5 Pololu S9V11F5 (3&ndash;16 V &rarr; 5 V / 1.5 A)</td></tr>
            <tr><td>Protection</td><td>D2 reverse-battery + D1 USB back-feed</td></tr>
          </tbody>
        </table>
      </div>
    </div>
    {_footer_html("Source: hardware/bb1_wiring_board_v4/FINAL_REPORT_v4.md & bb1_wiring_board_v4_pins.csv.", "Backup A1")}""")

    # A2
    add(2, "grid-light", f"""
    {_header_html("Q&A Backup A2 · Firmware Mathematics", "6-Bit Chording & Hamming-Distance Analysis", "A2")}
    <table class="hair-tbl mt-10">
      <thead><tr><th>Metric</th><th>Value</th><th>Engineering Impact</th></tr></thead>
      <tbody>
        <tr><td>Code Space</td><td>2<sup>6</sup> &minus; 1 = <strong>63</strong> chords</td><td>252 outputs across 4 layers (EN, BN, Shift EN/Nums/Math, Shift BN Matras)</td></tr>
        <tr><td>Hamming-1 English Pairs</td><td><strong>51 pairs</strong></td><td>Guides future autocorrect; release-commit eliminates finger-skew splits</td></tr>
        <tr><td>Legacy Window (Retired)</td><td>180 ms + 50 ms (~52 WPM)</td><td>Split slow fingers (&gt;180 ms) &amp; blocked fast Perkins bursts</td></tr>
        <tr><td>Current v2.1 Engine</td><td>15 ms debounce &middot; <strong>0 ms wait</strong></td><td>Fires immediately on release (&gt;100 WPM peak); 5,000 ms stuck-key guard</td></tr>
        <tr><td>Live Timing Control</td><td>DEBOUNCE:5..50 / WINDOW</td><td>Tunable live over BLE NUS or USB; RESET_TIMING restores defaults</td></tr>
        <tr><td>Shift &amp; Capital Logic</td><td>Hold=Mod &middot; Tap=BKSP</td><td>Dot 6 alone cycles CAP_ONCE &rarr; CAP_LOCK &rarr; CAP_OFF</td></tr>
      </tbody>
    </table>
    {_footer_html("Source: braile/braile.ino v2.1 & Technical Documentation Section 3.", "Backup A2")}""")

    # A3
    add(3, "grid-light", f"""
    {_header_html("Q&A Backup A3 · Asia-Pacific Expansion", "22-Country Rollout Matrix (210.9M Blind + MSVI)", "A3")}
    <table class="hair-tbl tbl-compact mt-8">
      <thead><tr><th>Tier</th><th>Economies (22 Total)</th><th>Script Family</th><th>Go-To-Market &amp; Power Fit</th></tr></thead>
      <tbody>
        <tr><td><strong>Tier 1 (5)</strong></td><td>Bangladesh, India, Indonesia, Malaysia, Pakistan</td><td>Bharati / Malay / Urdu</td><td>Direct NGO &amp; blind-school packs; JP1 4&times;AA or 5V buck-boost</td></tr>
        <tr><td><strong>Tier 2 (8)</strong></td><td>Vietnam, Thailand, Philippines, Sri Lanka, Nepal, Myanmar, Cambodia, Laos</td><td>Vietnamese / Thai / Sinhala / Devanagari / Khmer</td><td>1-array UTF-8 dictionary localization; Sponsor-a-Classroom ($200/10)</td></tr>
        <tr><td><strong>Tier 3 (9)</strong></td><td>China, Hong Kong, Taiwan, Singapore, Brunei, Japan, South Korea, Australia, New Zealand</td><td>UEB / Mandarin / Japanese / Korean</td><td>Inclusive school retail ($30+) cross-subsidizes rural Impact Fund</td></tr>
      </tbody>
    </table>
    <p class="micro-body mt-14">Full country-by-country workbook (<strong>BrailleBridge_22_Country_AsiaPacific_Expansion.xlsx</strong>) with 233 live formulas ready to open on laptop.</p>
    {_footer_html("Sources: IAPB Vision Atlas / GBD 2020; World Bank (2025); HKSAR C&SD No. 63; WIPO Marrakesh.", "Backup A3")}""")

    # A4
    add(4, "grid-light", f"""
    {_header_html("Q&A Backup A4 · Financial Model", "3-Year Buy-to-Give P&L & Package Pricing", "A4")}
    <div class="two-col-54">
      <table class="hair-tbl tbl-compact">
        <thead><tr><th>Year</th><th class="num-r">Paid</th><th class="num-r">Revenue</th><th class="num-r">Surplus</th><th class="num-r">Impact (70%)</th><th class="num-r">Free Units</th></tr></thead>
        <tbody>
          <tr><td>Year 1</td><td class="num-r">500</td><td class="num-r">$14,250</td><td class="num-r">$6,750</td><td class="num-r orange">$4,725</td><td class="num-r">236</td></tr>
          <tr><td>Year 2</td><td class="num-r">2,000</td><td class="num-r">$57,000</td><td class="num-r">$27,000</td><td class="num-r orange">$18,900</td><td class="num-r">945</td></tr>
          <tr><td>Year 3</td><td class="num-r">5,000</td><td class="num-r">$142,500</td><td class="num-r">$67,500</td><td class="num-r orange">$47,250</td><td class="num-r">2,362</td></tr>
          <tr class="row-bb"><td><strong>Total</strong></td><td class="num-r"><strong>7,500</strong></td><td class="num-r"><strong>$213,750</strong></td><td class="num-r"><strong>$101,250</strong></td><td class="num-r orange"><strong>$70,875</strong></td><td class="num-r"><strong>3,543</strong></td></tr>
        </tbody>
      </table>
      <table class="hair-tbl tbl-compact">
        <thead><tr><th>Package</th><th class="num-r">Units</th><th class="num-r">Price</th><th class="num-r">Free Funded</th></tr></thead>
        <tbody>
          <tr><td>Single Device</td><td class="num-r">1</td><td class="num-r">$30</td><td class="num-r">0.5</td></tr>
          <tr><td>Starter Pack</td><td class="num-r">5</td><td class="num-r">$150</td><td class="num-r">2.6</td></tr>
          <tr><td>Classroom (5% off)</td><td class="num-r">10</td><td class="num-r">$285</td><td class="num-r">4.7</td></tr>
          <tr><td>School (10% off)</td><td class="num-r">25</td><td class="num-r">$675</td><td class="num-r">10.5</td></tr>
          <tr class="row-bb"><td><strong>Sponsor a Class</strong></td><td class="num-r"><strong>10</strong></td><td class="num-r"><strong>$200</strong></td><td class="num-r orange"><strong>10.0 ($0 margin)</strong></td></tr>
        </tbody>
      </table>
    </div>
    {_footer_html("Source: BrailleBridge Business Model (2026) — planning assumptions at $28.50 avg ASP & $15 landed cost.", "Backup A4")}""")

    # A5
    add(5, "grid-light", f"""
    {_header_html("Q&A Backup A5 · Classroom Telemetry", "Multi-ESP32 BLE NUS, USB Serial & Exam Privacy", "A5")}
    <table class="hair-tbl mt-10">
      <thead><tr><th>Layer</th><th>Implementation</th><th>Classroom / Exam Benefit</th></tr></thead>
      <tbody>
        <tr><td><strong>Multi-ESP32 Pool</strong></td><td>RelayManager + BleManager (bleak + asyncio)</td><td>BrailleBridge 2 &amp; 3 stream into isolated Student Document Tabs</td></tr>
        <tr><td><strong>Radio Activation</strong></td><td>winrt.windows.devices.radios auto-enable + _op_lock</td><td>Prevents Windows BLE off-state failures &amp; scan collisions</td></tr>
        <tr><td><strong>USB Serial Option</strong></td><td>CP210x / CH9102 / CH340 at 115200 (dtr/rts=False)</td><td>Wired alternative if venue 2.4 GHz RF band is heavily congested</td></tr>
        <tr><td><strong>Stream Sanitizer</strong></td><td>Boot-byte filter + inline SYSTEM:BKSP / CAP splitter</td><td>Zero ROM boot garbage or raw control strings in student prose</td></tr>
        <tr><td><strong>Exam Privacy</strong></td><td>Local-only storage + silent linear Outemu Red switches</td><td>Zero cloud upload; silent typing preserves exam dignity &amp; integrity</td></tr>
      </tbody>
    </table>
    {_footer_html("Source: braille-desktop/relay.py, main.py, protocol.py & BrailleBridge_v12.exe.", "Backup A5")}""")

    # A6
    add(6, "grid-navy-pw", f"""
    {_header_html("Q&A Backup A6 · BB2 R&D Deep Dive", "Passive Friction Pins & Scaling Challenges", "A6", dark=True)}
    <div class="a6-grid">
      <div class="bb2-inset">{b64_img("bb2/bb2_miniv0_exploded.png", "BB2 Mini V0 Exploded CAD", "img-a6")}<div class="cap-dark">Mini V0 Exploded CAD (3.6&times;)</div></div>
      <div class="bb2-inset">{b64_img("bb2/bb2_pin_cross_section.png", "BB2 Passive Friction Pin Cross-Section", "img-a6")}<div class="cap-dark">Friction-Held Pin Cross-Section</div></div>
      <div class="bb2-inset">{b64_img("bb2/bb2_tablet_cutaway.png", "BB2 40x25 Tablet Cutaway Concept", "img-a6")}<div class="cap-dark">40&times;25 Cutaway Concept (Unbuilt)</div></div>
    </div>
    <table class="hair-tbl dark-tbl tbl-compact mt-10">
      <tbody>
        <tr><td><strong>Mini V0 Specs</strong></td><td>6&times;1 cells (36 pins) &middot; 5 actuators (3&times;SG90 + 28BYJ-48 + MG90S) &middot; 9 mm pitch &middot; 293&times;113&times;53 mm &middot; ~$17&ndash;$25 parts</td></tr>
        <tr><td><strong>Open R&amp;D Items</strong></td><td>1) 1&times; UKAAF 2.5 mm pitch miniaturization &middot; 2) Bench endurance &amp; finger force &middot; 3) Bangla encoding &middot; 4) Blind-reader trials</td></tr>
      </tbody>
    </table>
    {_footer_html("Sources: BrailleBridge2_Research_Case_Study.docx & braille_bridge_2_mini_v0.html (Folder 2 Figures).", "Backup A6", dark=True)}""")

    # A7
    add(7, "grid-light", f"""
    {_header_html("Q&A Backup A7 · Validation & Bangla Roadmap", "Institutional Evidence & Dictionary Audit", "A7")}
    <div class="partner-logo-bar-sm">
      {b64_img("logos/partners/berdo-new-logo-Z-1.png", "BERDO Logo", "p-logo-wide-sm")}
      {b64_img("logos/partners/ekushey", "Ekushey Padak Emblem", "p-logo-sq-sm")}
      {b64_img("logos/partners/du-logo.png", "Dhaka University Logo", "p-logo-sq-sm")}
      {b64_img("logos/partners/sightsavers-logo.png", "Sightsavers Logo", "p-logo-wide-sm")}
    </div>
    <table class="hair-tbl mt-12">
      <thead><tr><th>Area</th><th>Current Status</th><th>Next Verified Milestone</th></tr></thead>
      <tbody>
        <tr><td><strong>BERDO (Mirpur)</strong></td><td>Demonstrated with founder Md. Saidul Huq &amp; staff</td><td>Supervised classroom pilot measuring speed, accuracy &amp; repair cost</td></tr>
        <tr><td><strong>DU &amp; Sightsavers</strong></td><td>Benchmarked with blind students vs. Perkins Brailler</td><td>Formal consent-based exam writing study with DU Resource Centre</td></tr>
        <tr><td><strong>Bharati Bangla</strong></td><td>52-entry firmware table + 10 Shift vowel matras live</td><td>Full character-by-character audit with certified Bangla Braille teachers</td></tr>
        <tr><td><strong>NCTB STEM Symbols</strong></td><td>Core arithmetic (+ &minus; &times; &divide; =) &amp; digits live</td><td>Align extended math/science symbols with 2024 NCTB curriculum</td></tr>
      </tbody>
    </table>
    <div class="yt-bar-dual mt-10" data-role="diagram-label"><div class="yt-qr-row"><div class="qr-box">{b64_img("decor/qr_berdo_video.png", "Scan QR for BERDO Field Test Video", "qr-img")}</div><div class="yt-qr-col"><div class="qr-hint">SCAN QR OR CLICK</div><a class="yt-btn" href="https://youtu.be/4cl6KOXK6Is" target="_blank" rel="noopener"><span class="yt-play">&#9654;</span> BERDO Field Test &middot; youtu.be/4cl6KOXK6Is</a></div></div><div class="yt-qr-row"><div class="qr-box">{b64_img("decor/qr_du_video.png", "Scan QR for DU Field Test Video", "qr-img")}</div><div class="yt-qr-col"><div class="qr-hint">SCAN QR OR CLICK</div><a class="yt-btn" href="https://youtu.be/cBVkKMnPTk8" target="_blank" rel="noopener"><span class="yt-play">&#9654;</span> DU &amp; Sightsavers &middot; youtu.be/cBVkKMnPTk8</a></div></div></div>
    {_footer_html("BERDO (youtu.be/4cl6KOXK6Is); Dhaka University Resource Centre (youtu.be/cBVkKMnPTk8); braile/braile.ino.", "Backup A7")}""")

    return slides


def render_html_document(slides: list[dict[str, Any]], doc_title: str, nav_prefix: str = "") -> str:
    sections = [
        f'<section class="slide {s["surface"]}" data-slide="{s["num"]}" data-role="{s["role"]}">{s["inner"]}</section>'
        for s in slides
    ]
    nav_btns = "".join(
        f'<button onclick="go({i})">{nav_prefix}{s["num"]}</button>'
        for i, s in enumerate(slides)
    )
    pw_orange_b64 = base64.b64encode(asset_path("grids/grid_orange_patchwork.png").read_bytes()).decode("ascii")
    pw_navy_b64 = base64.b64encode(asset_path("grids/grid_navy_patchwork.png").read_bytes()).decode("ascii")
    pw_light_b64 = base64.b64encode(asset_path("grids/grid_light_patchwork.png").read_bytes()).decode("ascii")
    kicad_bg_b64 = base64.b64encode(asset_path("decor/kicad_canvas_overlay.png").read_bytes()).decode("ascii")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>{html_lib.escape(doc_title)}</title>
<style>
{font_face_css()}
:root {{
  --paper: {HEX_PAPER};
  --navy: {HEX_NAVY};
  --orange: {HEX_ORANGE};
  --orange-hi: {HEX_ORANGE_HI};
  --slate: {HEX_SLATE};
}}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{
  background: #101522;
  font-family: 'Poppins', -apple-system, BlinkMacSystemFont, sans-serif;
  color: var(--navy);
  -webkit-font-smoothing: antialiased;
}}
@page {{ size: 13.333in 7.5in; margin: 0; }}

/* Architectural Graph-Paper & Patchwork Canvases */
.grid-light {{
  background-color: var(--paper);
  background-image:
    linear-gradient(to right, rgba(0,18,66,0.055) 1px, transparent 1px),
    linear-gradient(to bottom, rgba(0,18,66,0.055) 1px, transparent 1px);
  background-size: 30px 30px;
  color: var(--navy);
}}
.grid-light-pw {{
  background-color: var(--paper);
  background-image: url('data:image/png;base64,{pw_light_b64}');
  background-size: cover;
  color: var(--navy);
}}
.grid-navy-pw {{
  background-color: var(--navy);
  background-image: url('data:image/png;base64,{pw_navy_b64}');
  background-size: cover;
  color: #FFFFFF;
}}
.grid-orange-pw {{
  background-color: var(--orange);
  background-image: url('data:image/png;base64,{pw_orange_b64}');
  background-size: cover;
  color: var(--navy);
}}

.slide {{
  width: 1280px;
  height: 720px;
  position: relative;
  overflow: hidden;
  padding: 32px 52px 24px 58px;
  display: flex;
  flex-direction: column;
  margin: 18px auto;
  box-shadow: 0 22px 60px rgba(0,0,0,0.45);
}}
.slide.split-cover, .slide.split-sidebar, .slide.grid-orange-pw {{ padding: 0; }}

@media print {{
  html, body {{ background: none; }}
  .deck-nav {{ display: none !important; }}
  .slide {{ margin: 0 !important; box-shadow: none !important; page-break-after: always; break-after: page; }}
  .slide:last-of-type {{ page-break-after: auto; break-after: auto; }}
}}

.deck-nav {{
  position: fixed; bottom: 12px; left: 50%; transform: translateX(-50%);
  background: rgba(0,18,66,0.92); padding: 6px 10px; border-radius: 3px;
  display: flex; gap: 4px; z-index: 999; border: 1px solid rgba(255,115,21,0.45);
}}
.deck-nav button {{
  background: transparent; color: #fff; border: none; padding: 4px 8px;
  font: 600 11px 'Poppins', sans-serif; cursor: pointer;
}}
.deck-nav button:hover {{ background: var(--orange-hi); }}

/* Decorative Architectural Edge Rail & Ghost Section Number */
.edge-rail {{ position: absolute; left: 0; top: 0; bottom: 0; width: 9px; z-index: 3; }}
.rail-navy {{ background: linear-gradient(to bottom, var(--orange-hi) 0%, var(--orange-hi) 24%, var(--navy) 24%, var(--navy) 100%); }}
.rail-orange {{ background: linear-gradient(to bottom, var(--orange-hi) 0%, var(--orange-hi) 100%); }}
.ghost-num {{
  position: absolute; right: 44px; top: 68px;
  font: 700 128px/1 'Noto Serif Ethiopic', 'Noto Serif', Georgia, serif;
  pointer-events: none; user-select: none; z-index: 0; letter-spacing: -0.04em;
}}
.ghost-light {{ color: rgba(0,18,66,0.045); }}
.ghost-dark {{ color: rgba(255,255,255,0.05); }}

/* Viewfinder Corner-Tick Frame Motif */
.bp-frame, .arch-stat-box, .navy-callout, .dark-panel, .dossier-card, .road-card, .bb2-hero-frame, .cover-stage-frame {{
  position: relative;
}}
.ft {{ position: absolute; width: 12px; height: 12px; pointer-events: none; z-index: 4; }}
.ft.tl {{ top: -1px; left: -1px; border-top: 2.5px solid var(--orange-hi); border-left: 2.5px solid var(--orange-hi); }}
.ft.tr {{ top: -1px; right: -1px; border-top: 2.5px solid var(--orange-hi); border-right: 2.5px solid var(--orange-hi); }}
.ft.bl {{ bottom: -1px; left: -1px; border-bottom: 2.5px solid var(--orange-hi); border-left: 2.5px solid var(--orange-hi); }}
.ft.br {{ bottom: -1px; right: -1px; border-bottom: 2.5px solid var(--orange-hi); border-right: 2.5px solid var(--orange-hi); }}
.frame-tag {{
  position: absolute; top: -10px; left: 16px; background: var(--paper); padding: 0 8px;
  font: 700 10px 'Poppins', sans-serif; color: var(--orange-hi); letter-spacing: 0.1em;
}}

/* Header */
.slide-hdr {{
  display: flex; justify-content: space-between; align-items: flex-start;
  margin-bottom: 14px; gap: 20px; position: relative; z-index: 2;
}}
.hdr-left {{ flex: 1; }}
.kicker {{
  font: 700 13px 'Poppins', sans-serif; color: var(--orange-hi);
  margin-bottom: 4px; letter-spacing: 0.04em; text-transform: uppercase;
  display: flex; align-items: center; gap: 7px;
}}
.k-dot {{ display: inline-block; width: 8px; height: 8px; background: var(--orange-hi); }}
.headline {{
  font: 700 36px/1.08 'Noto Serif Ethiopic', 'Noto Serif', Georgia, serif;
  letter-spacing: -0.015em; display: inline-block;
  border-bottom: 2.5px solid currentColor; padding-bottom: 4px;
}}
.headline-sm {{
  font: 700 31px/1.1 'Noto Serif Ethiopic', 'Noto Serif', Georgia, serif;
  letter-spacing: -0.015em; display: inline-block;
  border-bottom: 2.5px solid var(--navy); padding-bottom: 4px;
}}
.hdr-logo {{ height: 40px; width: auto; object-fit: contain; margin-top: 4px; }}
.hdr-logo-sm {{ height: 38px; width: auto; object-fit: contain; margin-top: 4px; }}

/* Footer */
.slide-ftr {{
  margin-top: auto; padding-top: 8px;
  border-top: 1px solid rgba(0,18,66,0.22);
  display: flex; justify-content: space-between; align-items: center;
  font: 400 10.5px 'Poppins', sans-serif; color: var(--slate);
  position: relative; z-index: 2;
}}
.ftr-dark {{ border-top-color: rgba(255,255,255,0.24); color: rgba(255,255,255,0.74); }}
.pnum {{ font-weight: 700; color: inherit; }}

/* Slide 1 Split Cover */
.cover-split {{ display: flex; width: 100%; height: 100%; }}
.cover-orange {{
  width: 54%; height: 100%; padding: 38px 46px 32px 50px;
  display: flex; flex-direction: column;
}}
.cover-top-bar {{ display: flex; justify-content: space-between; align-items: center; }}
.cover-top-tag {{ font: 700 11.5px 'Poppins', sans-serif; letter-spacing: 0.14em; color: var(--navy); }}
.cover-motif {{ height: 28px; width: auto; opacity: 0.85; }}
.cover-brand-wrap {{ margin-top: 26px; }}
.cover-main-logo {{ height: 74px; width: auto; object-fit: contain; }}
.cover-h1 {{
  font: 700 58px/1.02 'Noto Serif Ethiopic', 'Noto Serif', Georgia, serif;
  color: var(--navy); margin-top: 30px; letter-spacing: -0.02em;
}}
.cover-sub {{ font: 500 17.5px/1.42 'Poppins', sans-serif; color: #FFFFFF; margin-top: 18px; max-width: 490px; }}
.cover-braille-foot {{ margin-top: auto; border-top: 1.5px solid rgba(0,18,66,0.28); padding-top: 14px; }}
.cover-quote {{ font: 700 14.5px 'Noto Serif Ethiopic', 'Noto Serif', Georgia, serif; color: var(--navy); }}
.braille-dots {{ font-size: 13px; letter-spacing: 1px; color: var(--navy); margin-top: 4px; }}
.cover-right {{
  width: 46%; height: 100%; padding: 34px 40px 26px 38px;
  display: flex; flex-direction: column; justify-content: space-between;
}}
.cover-stage-frame {{
  flex: 1; border: 1px solid rgba(0,18,66,0.22); background: rgba(255,255,255,0.42);
  padding: 22px 18px 14px 18px; display: flex; flex-direction: column;
  align-items: center; justify-content: center; margin-bottom: 16px;
}}
.cover-device-img {{ max-width: 96%; max-height: 330px; object-fit: contain; }}
.cover-stats-row {{
  display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px;
  border-top: 2px solid var(--navy); border-bottom: 2px solid var(--navy);
  padding: 12px 0;
}}
.ns-val {{ font: 700 32px/1.05 'Poppins', sans-serif; color: var(--orange-hi); }}
.ns-lbl {{ font: 600 11.5px 'Poppins', sans-serif; color: var(--navy); margin-top: 2px; }}
.cover-meta-foot {{ display: flex; justify-content: space-between; font: 500 11.5px 'Poppins', sans-serif; color: var(--slate); margin-top: 10px; }}

/* Slide 2 Asymmetric Navy Sidebar + Paper Grid */
.asplit-wrap {{ display: flex; width: 100%; height: 100%; }}
.asplit-navy {{
  width: 34%; height: 100%; padding: 38px 34px 28px 38px;
  display: flex; flex-direction: column;
}}
.side-serif {{
  font: 700 38px/1.08 'Noto Serif Ethiopic', 'Noto Serif', Georgia, serif;
  color: #FFFFFF; margin-top: 14px; letter-spacing: -0.015em;
}}
.side-rule {{ width: 64px; height: 3px; background: var(--orange-hi); margin: 18px 0; }}
.side-copy {{ font: 400 14.5px/1.55 'Poppins', sans-serif; color: #E2E8F5; }}
.side-bottom {{ margin-top: auto; }}
.side-motif {{ height: 34px; width: auto; margin-bottom: 14px; }}
.side-stat-pill {{
  border-top: 1.5px solid rgba(255,255,255,0.28); padding-top: 12px;
  display: flex; flex-direction: column; gap: 3px;
}}
.ssp-big {{ font: 700 30px/1 'Poppins', sans-serif; color: var(--orange-hi); }}
.ssp-sub {{ font: 400 12px/1.4 'Poppins', sans-serif; color: #E2E8F5; }}
.asplit-main {{
  width: 66%; height: 100%; padding: 32px 44px 24px 40px;
  display: flex; flex-direction: column;
}}
.asplit-top {{ display: flex; justify-content: space-between; align-items: flex-start; gap: 16px; }}
.stat-grid-2x2 {{
  display: grid; grid-template-columns: 1fr 1fr; gap: 22px; margin: auto 0;
}}
.arch-stat-box {{
  border: 1px solid rgba(0,18,66,0.2); background: rgba(255,255,255,0.52);
  padding: 20px 22px 18px 22px;
}}
.arch-stat-accent {{ border-left: 4px solid var(--navy); background: rgba(0,18,66,0.04); }}
.bs-num {{ font: 700 48px/1 'Poppins', sans-serif; color: var(--orange-hi); letter-spacing: -0.02em; }}
.bs-title {{ font: 700 15.5px 'Poppins', sans-serif; color: var(--navy); margin-top: 6px; }}
.bs-cap {{ font: 400 12px/1.35 'Poppins', sans-serif; color: var(--slate); margin-top: 3px; }}
.light-cap {{ color: #E2E8F5 !important; }}

/* Corner-Bracket Badges */
.cbadge {{
  width: 48px; height: 48px; background: var(--navy); position: relative;
  display: flex; align-items: center; justify-content: center; flex-shrink: 0;
}}
.cbadge-orange {{ background: var(--orange-hi); }}
.cbadge-orange .cb {{ background: var(--orange-hi); }}
.cb-num {{ font: 700 20px 'Poppins', sans-serif; color: #FFFFFF; }}
.cb {{ position: absolute; width: 8px; height: 8px; background: var(--navy); }}
.cb.tl {{ top: -4px; left: -4px; }} .cb.tr {{ top: -4px; right: -4px; }}
.cb.bl {{ bottom: -4px; left: -4px; }} .cb.br {{ bottom: -4px; right: -4px; }}

/* Slide 3 Steps & Flow Ribbon */
.steps-col {{ display: flex; flex-direction: column; gap: 16px; justify-content: center; }}
.step-row {{ display: flex; align-items: center; gap: 16px; }}
.step-indent {{ justify-content: flex-end; }}
.st-title {{ font: 700 19px/1.1 'Poppins', sans-serif; color: var(--navy); }}
.st-desc {{ font: 400 13px/1.35 'Poppins', sans-serif; color: var(--navy); margin-top: 2px; max-width: 390px; }}
.bp-frame {{
  border: 1px solid rgba(0,18,66,0.24); background: rgba(255,255,255,0.46);
  padding: 18px 18px 14px 18px; display: flex; flex-direction: column; align-items: center;
}}
.bp-tall {{ height: 100%; justify-content: center; }}
.biling-pill {{
  margin-top: 12px; padding: 6px 14px; background: var(--navy); color: #FFFFFF;
  font: 500 12px 'Poppins', sans-serif;
}}
.flow-ribbon {{
  display: flex; align-items: center; justify-content: space-between; gap: 10px;
  margin-top: 16px; padding: 11px 18px;
  background: var(--navy); color: #FFFFFF; border-left: 5px solid var(--orange-hi);
}}
.fr-node {{ font: 600 13px 'Poppins', sans-serif; display: flex; align-items: center; gap: 8px; }}
.fr-num {{ background: var(--orange-hi); color: #FFFFFF; padding: 1px 6px; font: 700 11px 'Poppins', sans-serif; }}
.fr-node-hi {{ color: #FFD2B3; }}
.fr-arr {{ color: var(--orange-hi); font: 700 20px 'Poppins', sans-serif; }}

/* Stamps & Tables */
.stamp {{
  display: inline-block; padding: 3px 10px; font: 700 11.5px/1.1 'Poppins', sans-serif;
  color: #FFFFFF; letter-spacing: 0.03em; border-radius: 0px;
}}
.stamp-orange {{ background: var(--orange-hi); }}
.stamp-navy {{ background: var(--navy); }}

.hair-tbl, .comp-tbl {{ width: 100%; border-collapse: collapse; }}
.hair-tbl th, .comp-tbl th {{
  font: 700 12px 'Poppins', sans-serif; color: var(--navy); text-align: left;
  padding: 7px 6px; border-bottom: 2px solid var(--navy); text-transform: uppercase; letter-spacing: 0.03em;
}}
.hair-tbl td, .comp-tbl td {{
  font: 400 13px/1.32 'Poppins', sans-serif; color: var(--navy);
  padding: 8px 6px; border-bottom: 1px solid rgba(0,18,66,0.2);
}}
.comp-tbl td {{ padding: 11px 7px; font-size: 13.5px; }}
.tbl-compact th, .tbl-compact td {{ padding: 6.5px 6px; font-size: 12.2px; }}
.dark-tbl td {{ color: #E2E8F5; border-bottom-color: rgba(255,255,255,0.22); }}
.bold-num {{ font-weight: 700 !important; }}
.num-r {{ text-align: right !important; }}
.row-total td {{ border-top: 2px solid var(--navy); border-bottom: none; padding-top: 9px; }}
.row-bb td {{ border-top: 2px solid var(--navy); border-bottom: 2px solid var(--navy); font-weight: 600; background: rgba(255,115,21,0.06); }}

/* Slide 4 Navy Callout & Checklist */
.navy-callout {{
  padding: 24px 24px 18px 24px; color: #FFFFFF; display: flex; flex-direction: column; height: 100%; justify-content: center;
}}
.nc-title {{ font: 700 22px 'Noto Serif Ethiopic', 'Noto Serif', Georgia, serif; color: #FFFFFF; border-bottom: 2px solid var(--orange-hi); display: inline-block; padding-bottom: 3px; margin-top: 4px; }}
.nc-big {{ font: 700 62px/1 'Poppins', sans-serif; color: var(--orange-hi); margin-top: 14px; }}
.nc-sub {{ font: 600 13.5px 'Poppins', sans-serif; color: #E2E8F5; margin-top: 4px; }}
.nc-rule {{ height: 1px; background: rgba(255,255,255,0.24); margin: 14px 0; }}
.nc-row {{ display: flex; justify-content: space-between; font: 500 13px/1.6 'Poppins', sans-serif; color: #E2E8F5; }}
.nc-motif {{ height: 24px; width: auto; align-self: flex-end; margin-top: 14px; }}
.six-strip {{ display: flex; flex-wrap: wrap; gap: 14px; font: 600 12px 'Poppins', sans-serif; color: var(--navy); }}
.six-item {{ display: flex; align-items: center; gap: 6px; }}
.o-dot {{ display: inline-block; width: 7px; height: 7px; border-radius: 50%; background: var(--orange-hi); flex-shrink: 0; }}

/* Slide 5 Dim Pills & Repair Cards */
.dim-pills {{ display: flex; gap: 8px; margin-bottom: 10px; }}
.dim-pill {{ background: var(--navy); color: #FFFFFF; font: 700 11px 'Poppins', sans-serif; padding: 3px 10px; }}
.dim-orange {{ background: var(--orange-hi); }}
.repair-grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; }}
.rep-card {{
  border-top: 2.5px solid var(--orange-hi); background: rgba(0,18,66,0.045);
  padding: 9px 10px; display: flex; flex-direction: column; gap: 2px;
}}
.rep-card strong {{ font: 700 12px 'Poppins', sans-serif; color: var(--navy); }}
.rep-card span {{ font: 400 11px/1.3 'Poppins', sans-serif; color: var(--slate); }}

/* Slide 6 Dark Firmware */
.stat-strip-4 {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 20px; }}
.dark-kpi {{ border-left: 3px solid var(--orange-hi); padding-left: 14px; }}
.dark-flow-line {{
  display: flex; align-items: center; justify-content: space-between;
  margin-top: 22px; padding: 14px 18px;
  background: rgba(255,255,255,0.05);
  border-top: 1.5px solid rgba(255,255,255,0.28);
  border-bottom: 1.5px solid rgba(255,255,255,0.28);
}}
.df-k {{ font: 700 10.5px 'Poppins', sans-serif; color: var(--orange-hi); letter-spacing: 0.1em; }}
.df-v {{ font: 600 15px 'Poppins', sans-serif; color: #FFFFFF; margin-top: 3px; }}
.df-arrow {{ font: 700 22px 'Poppins', sans-serif; color: var(--orange-hi); }}
.dark-panel {{
  border: 1px solid rgba(255,255,255,0.22); background: rgba(255,255,255,0.045);
  padding: 16px 20px;
}}
.dp-kicker {{ font: 700 10.5px 'Poppins', sans-serif; color: var(--orange-hi); letter-spacing: 0.1em; }}
.dp-title {{ font: 700 16.5px 'Poppins', sans-serif; color: #FFFFFF; margin-top: 4px; }}
.dp-body {{ font: 400 13px/1.45 'Poppins', sans-serif; color: #D8E0F2; margin-top: 6px; }}

/* Slide 7 PCB */
.pcb-badge-row {{ display: flex; gap: 10px; margin-top: 12px; flex-wrap: wrap; justify-content: center; }}
.pcb-badge-row span {{
  border: 1px solid var(--navy); padding: 2px 9px;
  font: 600 10.5px 'Poppins', sans-serif; color: var(--navy);
}}
.kicad-stage {{
  background-color: #0B1326 !important;
  background-image: url('data:image/png;base64,{kicad_bg_b64}') !important;
  background-size: 100% 100% !important;
  border: 1px solid rgba(165,200,255,0.28) !important;
}}
.frame-tag-kicad {{
  background: #0B1326 !important; color: var(--orange-hi) !important;
  border: 1px solid rgba(255,115,21,0.45); padding: 2px 10px !important; top: -11px !important;
}}
.pcb-badge-dark span {{
  border-color: rgba(165,200,255,0.45) !important; color: #E2E8F5 !important;
  background: rgba(11,19,38,0.75);
}}
.arch-kpi-sm {{ border-left: 3.5px solid var(--orange-hi); padding-left: 14px; }}

/* Slide 8 Live Demo Navy Card */
.live-navy-card {{
  background: var(--navy); color: #FFFFFF; padding: 14px 18px;
  border-left: 5px solid var(--orange-hi);
}}
.lnc-top {{ display: flex; align-items: center; gap: 10px; }}
.lnc-head {{ font: 700 14.5px 'Poppins', sans-serif; color: #FFFFFF; }}
.lnc-body {{ font: 400 12.5px/1.42 'Poppins', sans-serif; color: #E2E8F5; margin-top: 6px; }}

/* Slide 9 Platform Strip */
.plat-strip {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; }}
.plat-card {{
  border-left: 4px solid var(--navy); background: rgba(255,255,255,0.62);
  border-top: 1px solid rgba(0,18,66,0.16); border-right: 1px solid rgba(0,18,66,0.16); border-bottom: 1px solid rgba(0,18,66,0.16);
  padding: 12px 14px;
}}
.plat-card-orange {{ border-left-color: var(--orange-hi); }}
.pc-k {{ font: 700 10px 'Poppins', sans-serif; color: var(--orange-hi); letter-spacing: 0.08em; }}
.pc-t {{ font: 700 14.5px 'Poppins', sans-serif; color: var(--navy); margin-top: 2px; }}
.pc-d {{ font: 400 12px/1.38 'Poppins', sans-serif; color: var(--slate); margin-top: 3px; }}

/* Slide 10 Partner Strip & Field Insights */
.partner-logo-bar {{
  display: flex; align-items: center; justify-content: space-around;
  padding: 14px 10px; border-top: 2px solid var(--navy); border-bottom: 2px solid var(--navy);
  background: rgba(255,255,255,0.48);
}}
.p-logo-wide {{ height: 56px; max-width: 230px; object-fit: contain; }}
.p-logo-sq {{ height: 66px; max-width: 98px; object-fit: contain; }}
.partner-logo-bar-sm {{
  display: flex; align-items: center; justify-content: space-around;
  padding: 12px 10px; border-bottom: 1.5px solid var(--navy);
}}
.p-logo-wide-sm {{ height: 46px; max-width: 190px; object-fit: contain; }}
.p-logo-sq-sm {{ height: 54px; max-width: 82px; object-fit: contain; }}
.dossier-card {{
  border: 1px solid rgba(0,18,66,0.22); background: rgba(255,255,255,0.5);
  padding: 16px 18px;
}}
.field-insight-bar {{
  background: var(--navy); color: #FFFFFF; padding: 11px 18px;
  display: flex; align-items: center; justify-content: space-between; gap: 14px;
  font: 500 12px 'Poppins', sans-serif; border-left: 5px solid var(--orange-hi);
}}
.fib-tag {{ font: 700 10.5px 'Poppins', sans-serif; color: var(--orange-hi); letter-spacing: 0.08em; white-space: nowrap; }}
.yt-btn {{
  display: inline-flex; align-items: center; gap: 8px; width: 100%; justify-content: center;
  background: var(--orange-hi); color: #FFFFFF !important; text-decoration: none;
  padding: 7px 12px; font: 600 11.5px 'Poppins', sans-serif; letter-spacing: 0.01em;
}}
.yt-play {{ display: inline-block; font-size: 10px; background: var(--navy); color: #FFFFFF; padding: 2px 6px; }}
.yt-bar-dual {{ display: grid; grid-template-columns: 1fr 1fr; gap: 18px; }}
.yt-qr-row {{ display: flex; align-items: center; gap: 12px; }}
.qr-box {{ width: 72px; height: 72px; flex-shrink: 0; border: 1.5px solid var(--navy); background: #FFFFFF; padding: 3px; display: flex; align-items: center; justify-content: center; }}
.qr-img {{ width: 100%; height: 100%; object-fit: contain; }}
.yt-qr-col {{ flex: 1; display: flex; flex-direction: column; gap: 5px; }}
.qr-hint {{ font: 700 9.5px 'Poppins', sans-serif; color: var(--slate); letter-spacing: 0.08em; }}
.close-link {{ color: #FFFFFF; text-decoration: underline; text-underline-offset: 3px; }}

/* Slide 11 Business Model */
.orange-formula-bar {{
  background: var(--orange-hi); color: #FFFFFF; padding: 9px 14px;
  font: 500 12px/1.35 'Poppins', sans-serif;
}}
.pnl-strip {{
  display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px;
  border-top: 2px solid var(--navy); border-bottom: 2px solid var(--navy);
  padding: 10px 6px; background: rgba(255,255,255,0.45);
}}
.pnl-item {{ display: flex; flex-direction: column; }}
.pnl-v {{ font: 700 22px/1.05 'Poppins', sans-serif; color: var(--navy); }}
.pnl-l {{ font: 500 11px 'Poppins', sans-serif; color: var(--slate); margin-top: 2px; }}

/* Slide 12 APAC Scale */
.stat-strip-3-box {{
  display: grid; grid-template-columns: repeat(3, 1fr); gap: 22px;
  border-bottom: 1.5px solid rgba(0,18,66,0.22); padding-bottom: 10px;
}}
.kpi-line {{ display: flex; align-items: baseline; gap: 12px; }}
.bs-num-sm {{ font: 700 34px/1 'Poppins', sans-serif; color: var(--orange-hi); white-space: nowrap; }}
.kpi-lbl {{ font: 600 12.5px/1.25 'Poppins', sans-serif; color: var(--navy); }}
.img-apac-chart {{ max-width: 100%; max-height: 330px; object-fit: contain; }}
.navy-mini-bar {{
  background: var(--navy); color: #E2E8F5; padding: 10px 14px;
  font: 400 12px/1.4 'Poppins', sans-serif; border-left: 4px solid var(--orange-hi);
}}

/* Slide 13 Execution Roadmap & IP */
.road-rail {{ position: relative; margin-top: 16px; }}
.rr-line {{ position: absolute; top: 38px; left: 50px; right: 50px; height: 3px; background: var(--orange-hi); z-index: 0; }}
.road-grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 22px; position: relative; z-index: 1; }}
.road-card {{
  border: 1px solid rgba(0,18,66,0.24); background: #FFFFFF;
  padding: 20px 20px 18px 20px;
}}
.rc-top {{ display: flex; align-items: center; justify-content: space-between; }}
.rc-time {{ font: 700 11px 'Poppins', sans-serif; color: var(--orange-hi); letter-spacing: 0.08em; }}
.rc-title {{ font: 700 18px 'Poppins', sans-serif; color: var(--navy); margin-top: 12px; border-bottom: 2px solid var(--navy); display: inline-block; padding-bottom: 2px; }}
.rc-list {{ list-style: none; margin-top: 10px; display: flex; flex-direction: column; gap: 6px; }}
.rc-list li {{ font: 400 12.3px/1.35 'Poppins', sans-serif; color: var(--navy); padding-left: 14px; position: relative; }}
.rc-list li::before {{ content: ""; position: absolute; left: 0; top: 6px; width: 6px; height: 6px; background: var(--orange-hi); }}
.ip-split {{ display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }}
.ip-box {{ padding: 18px 22px; }}
.ip-navy {{ background: var(--navy); color: #FFFFFF; border-left: 5px solid var(--orange-hi); }}
.ip-paper {{ background: rgba(255,255,255,0.65); border: 1.5px solid var(--navy); border-left: 5px solid var(--navy); }}
.ip-k {{ font: 700 10.5px 'Poppins', sans-serif; color: var(--orange-hi); letter-spacing: 0.1em; }}
.ip-t {{ font: 700 16px 'Poppins', sans-serif; margin-top: 3px; }}
.ip-d {{ font: 400 12.3px/1.4 'Poppins', sans-serif; margin-top: 4px; opacity: 0.9; }}

/* Slide 14 BB2 Dark Masterpiece */
.bb2-thesis {{ font: 400 14.5px/1.45 'Poppins', sans-serif; color: #E2E8F5; }}
.bs-num-bb2 {{ font: 700 44px/1 'Poppins', sans-serif; color: var(--orange-hi); }}
.img-bb2-chart {{ max-width: 100%; max-height: 200px; object-fit: contain; }}
.bb2-bullets {{ display: flex; flex-direction: column; gap: 5px; font: 400 12.5px/1.35 'Poppins', sans-serif; color: #E2E8F5; }}
.bb2-bullets div {{ display: flex; align-items: center; gap: 8px; }}
.bb2-right {{ display: flex; flex-direction: column; gap: 10px; }}
.bb2-stage-pill {{ display: flex; align-items: center; gap: 10px; font: 600 11.5px 'Poppins', sans-serif; color: #FFD2B3; }}
.bb2-hero-frame {{
  border: 1px solid rgba(255,255,255,0.22); background: rgba(255,255,255,0.04);
  padding: 10px; display: flex; justify-content: center;
}}
.img-bb2-hero {{ max-width: 100%; max-height: 250px; object-fit: contain; }}
.bb2-dual-insets {{ display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }}
.bb2-inset {{
  border: 1px solid rgba(255,255,255,0.2); background: rgba(255,255,255,0.04);
  padding: 8px; display: flex; flex-direction: column; align-items: center;
}}
.img-bb2-mini {{ max-width: 100%; max-height: 112px; object-fit: contain; }}

/* Slide 15 Orange Patchwork Closing */
.close-wrap {{
  width: 100%; height: 100%; padding: 38px 58px 30px 58px;
  display: flex; flex-direction: column; justify-content: space-between;
}}
.close-top {{ display: flex; justify-content: space-between; align-items: center; font: 700 12px 'Poppins', sans-serif; letter-spacing: 0.14em; color: var(--navy); }}
.close-motif {{ height: 28px; width: auto; opacity: 0.85; }}
.close-center {{ display: flex; flex-direction: column; align-items: center; text-align: center; }}
.close-logo {{ height: 92px; width: auto; object-fit: contain; margin-bottom: 22px; }}
.close-h1 {{ font: 700 58px/1.06 'Noto Serif Ethiopic', 'Noto Serif', Georgia, serif; color: var(--navy); letter-spacing: -0.02em; }}
.close-sub {{ font: 600 19px 'Poppins', sans-serif; color: #FFFFFF; margin-top: 16px; }}
.close-foot {{ text-align: center; border-top: 1.5px solid rgba(0,18,66,0.28); padding-top: 14px; }}
.close-quote {{ font: 700 16px 'Noto Serif Ethiopic', 'Noto Serif', Georgia, serif; color: var(--navy); }}
.braille-dots-lg {{ font-size: 15px; letter-spacing: 1.5px; color: var(--navy); margin-top: 4px; }}
.close-contact {{ font: 600 12.5px 'Poppins', sans-serif; color: #FFFFFF; margin-top: 9px; }}

/* Shared Layout & Helpers */
.two-col-50 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 30px; flex: 1; align-items: center; }}
.two-col-52 {{ display: grid; grid-template-columns: 1.06fr 0.94fr; gap: 30px; flex: 1; align-items: center; }}
.two-col-56 {{ display: grid; grid-template-columns: 1.12fr 0.88fr; gap: 32px; flex: 1; align-items: center; }}
.two-col-62 {{ display: grid; grid-template-columns: 1.42fr 0.68fr; gap: 28px; flex: 1; align-items: center; }}
.two-col-46 {{ display: grid; grid-template-columns: 0.88fr 1.12fr; gap: 30px; flex: 1; align-items: center; }}
.two-col-48 {{ display: grid; grid-template-columns: 0.98fr 1.02fr; gap: 26px; flex: 1; align-items: center; }}
.two-col-54 {{ display: grid; grid-template-columns: 1.15fr 0.85fr; gap: 28px; flex: 1; align-items: start; margin-top: 12px; }}
.naked-row-2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }}
.dual-img-stack {{ display: flex; flex-direction: column; gap: 10px; align-items: center; }}
.pcb-pair {{ display: grid; grid-template-columns: 1fr 1fr; gap: 14px; align-items: center; width: 100%; }}
.img-slot, .visual-col {{ display: flex; flex-direction: column; align-items: center; }}
.img-hero-med {{ max-width: 100%; max-height: 270px; object-fit: contain; }}
.img-hw-top {{ max-width: 100%; max-height: 195px; object-fit: contain; }}
.img-hw-bot {{ max-width: 100%; max-height: 195px; object-fit: contain; }}
.img-pcb {{ max-width: 100%; max-height: 285px; object-fit: contain; }}
.img-desktop {{ max-width: 100%; max-height: 390px; object-fit: contain; border: 1px solid rgba(0,18,66,0.16); }}
.img-desktop-sm {{ max-width: 100%; max-height: 315px; object-fit: contain; border: 1px solid rgba(0,18,66,0.16); }}
.img-chart {{ max-width: 100%; max-height: 325px; object-fit: contain; }}
.img-a-big {{ max-width: 100%; max-height: 410px; object-fit: contain; }}
.a6-grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; margin-top: 8px; }}
.img-a6 {{ max-width: 100%; max-height: 255px; object-fit: contain; }}
.subhead-ul {{ font: 700 16px 'Poppins', sans-serif; color: var(--navy); display: inline-block; border-bottom: 2px solid var(--navy); padding-bottom: 2px; }}
.kicker-sm {{ font: 700 11.5px 'Poppins', sans-serif; color: var(--orange-hi); letter-spacing: 0.08em; }}
.micro-body {{ font: 400 13.5px/1.42 'Poppins', sans-serif; color: var(--navy); margin-top: 6px; }}
.footnote-sm {{ font: 400 10.5px 'Poppins', sans-serif; color: var(--slate); margin-top: 6px; }}
.cap-center {{ font: 500 11px 'Poppins', sans-serif; color: var(--slate); text-align: center; margin-top: 6px; }}
.cap-dark {{ font: 500 11px 'Poppins', sans-serif; color: rgba(255,255,255,0.78); text-align: center; margin-top: 4px; }}
.orange {{ color: var(--orange-hi) !important; }}
.al-c {{ text-align: center !important; }} .al-r {{ text-align: right !important; }}
.mt-4 {{ margin-top: 4px; }} .mt-6 {{ margin-top: 6px; }} .mt-8 {{ margin-top: 8px; }}
.mt-10 {{ margin-top: 10px; }} .mt-12 {{ margin-top: 12px; }} .mt-14 {{ margin-top: 14px; }}
</style>
</head>
<body>
{"".join(sections)}
<div class="deck-nav">{nav_btns}</div>
<script>
let cur = 0;
const slides = document.querySelectorAll('.slide');
function go(i) {{
  cur = Math.max(0, Math.min(slides.length - 1, i));
  slides[cur].scrollIntoView({{ behavior: 'smooth', block: 'center' }});
}}
document.addEventListener('keydown', (e) => {{
  if (e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ') {{ e.preventDefault(); go(cur + 1); }}
  if (e.key === 'ArrowLeft' || e.key === 'PageUp') {{ e.preventDefault(); go(cur - 1); }}
}});
</script>
</body>
</html>"""


def export_pdf_via_chrome(html_path: Path, pdf_path: Path) -> None:
    uri = html_path.resolve().as_uri()
    cmd = [
        str(CHROME_EXE),
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--print-to-pdf-no-header",
        f"--print-to-pdf={pdf_path}",
        uri,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    if res.returncode != 0 or not pdf_path.exists():
        raise RuntimeError(f"Chrome PDF export failed: {res.stderr}")


# ---------------------------------------------------------------------------
# NATIVE HAND-EDITABLE PPTX BUILDER (Matching Architectural Brochure System)
# ---------------------------------------------------------------------------

def _set_bg(slide, rgb: RGBColor, grid_rel: str | None = None) -> None:
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = rgb
    if grid_rel:
        gp = asset_path(grid_rel)
        pic = slide.shapes.add_picture(str(gp), Inches(0), Inches(0), width=Inches(13.333), height=Inches(7.5))
        pic.name = f"graph_grid_{Path(grid_rel).stem}"


def _rect(slide, l: float, t: float, w: float, h: float, fill_rgb: RGBColor | None = None, line_rgb: RGBColor | None = None, line_pt: float = 1.0, name: str | None = None):
    shp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(l), Inches(t), Inches(w), Inches(h))
    if name:
        shp.name = name
    if fill_rgb is not None:
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill_rgb
    else:
        shp.fill.background()
    if line_rgb is not None:
        shp.line.color.rgb = line_rgb
        shp.line.width = Pt(line_pt)
    else:
        shp.line.fill.background()
    return shp


def _frame_box(slide, l: float, t: float, w: float, h: float, fill_rgb: RGBColor | None = None, border_rgb: RGBColor = RGB_RULE_LIGHT):
    _rect(slide, l, t, w, h, fill_rgb=fill_rgb, line_rgb=border_rgb, line_pt=0.75)
    # Architectural orange corner ticks (brochure viewfinder motif)
    tk = 0.14
    th = 0.032
    for x, y, rw, rh in [
        (l, t, tk, th), (l, t, th, tk),
        (l + w - tk, t, tk, th), (l + w - th, t, th, tk),
        (l, t + h - th, tk, th), (l, t + h - tk, th, tk),
        (l + w - tk, t + h - th, tk, th), (l + w - th, t + h - tk, th, tk),
    ]:
        _rect(slide, x, y, rw, rh, fill_rgb=RGB_ORANGE_HI)


def _tb(
    slide, l: float, t: float, w: float, h: float, text: str,
    font: str = "Poppins", size: float = 14, bold: bool = False,
    color: RGBColor = RGB_NAVY, align=PP_ALIGN.LEFT, underline: bool = False,
    line_spacing: float = 1.15, name: str | None = None, url: str | None = None,
):
    tb = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    if name:
        tb.name = name
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.02)
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = line_spacing
    run = p.add_run()
    run.text = text
    run.font.name = font
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.underline = underline
    run.font.color.rgb = color
    if url:
        run.hyperlink.address = url
    return tb


def _rule(slide, l: float, t: float, w: float, color: RGBColor = RGB_NAVY, pt: float = 1.5):
    ln = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(l), Inches(t), Inches(l + w), Inches(t))
    ln.line.color.rgb = color
    ln.line.width = Pt(pt)
    return ln


def _pic_fit(slide, rel: str, l: float, t: float, max_w: float, max_h: float, alt: str = ""):
    p = asset_path(rel)
    with Image.open(p) as im:
        iw, ih = im.size
    ratio = min(max_w / iw, max_h / ih)
    w, h = iw * ratio, ih * ratio
    x = l + (max_w - w) / 2
    y = t + (max_h - h) / 2
    pic = slide.shapes.add_picture(str(p), Inches(x), Inches(y), width=Inches(w), height=Inches(h))
    pic.name = alt or Path(rel).name
    return pic


def _stamp(slide, l: float, t: float, w: float, h: float, label: str, orange: bool = True):
    shp = _rect(slide, l, t, w, h, fill_rgb=RGB_ORANGE_HI if orange else RGB_NAVY, name=f"badge_{label}")
    tf = shp.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = label
    r.font.name = "Poppins"
    r.font.size = Pt(10.5)
    r.font.bold = True
    r.font.color.rgb = RGB_WHITE
    return shp


def _corner_badge(slide, l: float, t: float, num: str, orange: bool = False):
    col = RGB_ORANGE_HI if orange else RGB_NAVY
    sz = 0.52
    main = _rect(slide, l, t, sz, sz, fill_rgb=col, name=f"badge_{num}")
    tf = main.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = num
    r.font.name = "Poppins"
    r.font.size = Pt(18)
    r.font.bold = True
    r.font.color.rgb = RGB_WHITE
    n = 0.085
    for dx, dy in ((-0.045, -0.045), (sz - 0.04, -0.045), (-0.045, sz - 0.04), (sz - 0.04, sz - 0.04)):
        _rect(slide, l + dx, t + dy, n, n, fill_rgb=col)


def _hdr_ftr(slide, notes: str, kicker: str, title: str, ghost: str, source: str, num_label: str, dark: bool = False):
    _set_bg(slide, RGB_NAVY if dark else RGB_PAPER, "grids/grid_navy_patchwork.png" if dark else "grids/grid_light.png")
    # Decorative vertical accent rail
    _rect(slide, 0, 0, 0.10, 1.85, fill_rgb=RGB_ORANGE_HI)
    _rect(slide, 0, 1.85, 0.10, 5.65, fill_rgb=RGB_ORANGE_HI if dark else RGB_NAVY)
    # Ghost editorial section number
    _tb(slide, 10.60, 0.65, 2.25, 1.40, ghost, "Noto Serif Ethiopic", 84, True, RGB_GHOST_DARK if dark else RGB_GHOST_LIGHT, PP_ALIGN.RIGHT, name="badge_ghost")
    fg = RGB_WHITE if dark else RGB_NAVY
    _rect(slide, 0.58, 0.43, 0.09, 0.09, fill_rgb=RGB_ORANGE_HI)
    _tb(slide, 0.74, 0.34, 9.6, 0.30, kicker.upper(), "Poppins", 11.5, True, RGB_ORANGE_HI, name="kicker")
    _tb(slide, 0.58, 0.64, 10.2, 0.58, title, "Noto Serif Ethiopic", 30, True, fg, underline=True, name="slide_title")
    logo_rel = "logos/logo-mark-white.png" if dark else "logos/logo-braille.png"
    _pic_fit(slide, logo_rel, 11.15, 0.38, 1.60, 0.55, alt="BrailleBridge Official Logo")
    _rule(slide, 0.58, 6.94, 12.17, RGB_SOFT_WHITE if dark else RGB_RULE_LIGHT, 0.75)
    _tb(slide, 0.58, 7.01, 10.6, 0.28, source, "Poppins", 9, False, RGB_SOFT_WHITE if dark else RGB_SLATE, name="footer_source")
    _tb(slide, 11.35, 7.01, 1.40, 0.28, num_label, "Poppins", 9.5, True, fg, PP_ALIGN.RIGHT, name="slide_num")
    slide.notes_slide.notes_text_frame.text = notes


def _hair_table(slide, l: float, t: float, w: float, rows: list[list[str]], col_widths: list[float], font_sz: float = 11.5, dark: bool = False, header: bool = True):
    nrows, ncols = len(rows), len(rows[0])
    row_h = 0.34 if font_sz <= 11 else 0.40
    tbl_shape = slide.shapes.add_table(nrows, ncols, Inches(l), Inches(t), Inches(w), Inches(row_h * nrows))
    tbl = tbl_shape.table
    for ci, cw in enumerate(col_widths):
        tbl.columns[ci].width = Inches(cw)
    fg = RGB_WHITE if dark else RGB_NAVY
    for ri, rdata in enumerate(rows):
        for ci, val in enumerate(rdata):
            cell = tbl.cell(ri, ci)
            cell.fill.background()
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.RIGHT if (ci == ncols - 1 and val.startswith(("$", "-", "+", "0", "1", "2", "5", "7"))) else PP_ALIGN.LEFT
            run = p.add_run()
            run.text = val
            run.font.name = "Poppins"
            run.font.size = Pt(font_sz)
            run.font.bold = (header and ri == 0) or (ri == nrows - 1 and val.startswith(("Total", "BrailleBridge", "$11.70", "$70", "7,500", "Sponsor")))
            run.font.color.rgb = RGB_ORANGE_HI if ("$10.50" in val or "$70,875" in val or "$11.70" in val or "Tier 1" in val) else fg
    return tbl_shape


def build_main_pptx_deck(out_pptx: Path) -> None:
    """EXACTLY 15 SLIDES TOTAL in Championship Order."""
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # SLIDE 1: BOLD PATCHWORK ORANGE / PAPER SPLIT COVER
    s1 = prs.slides.add_slide(blank)
    _set_bg(s1, RGB_PAPER, "grids/grid_light_patchwork.png")
    _rect(s1, 0, 0, 7.20, 7.5, fill_rgb=RGB_ORANGE)
    og = s1.shapes.add_picture(str(asset_path("grids/grid_orange_patchwork.png")), Inches(0), Inches(0), width=Inches(7.20), height=Inches(7.5))
    og.name = "graph_grid_orange_patchwork"
    _tb(s1, 0.54, 0.42, 4.6, 0.28, "APICTA INTERNATIONAL CHAMPIONSHIP", "Poppins", 10.5, True, RGB_NAVY, name="kicker")
    _pic_fit(s1, "decor/braille_matrix_orange.png", 5.20, 0.38, 1.55, 0.38, alt="Decorative Braille Matrix")
    _pic_fit(s1, "logos/logo-braille-on-orange.png", 0.54, 0.96, 3.25, 0.92, alt="BrailleBridge Official Logo")
    _tb(s1, 0.54, 2.24, 6.2, 1.85, "Braille Shouldn't\nCost $1,895.", "Noto Serif Ethiopic", 48, True, RGB_NAVY, line_spacing=1.03, name="slide_title")
    _tb(s1, 0.54, 4.30, 6.1, 0.90, "A $30 mechanical Braille keyboard & live multi-student classroom bridge.", "Poppins", 16.5, False, RGB_WHITE, line_spacing=1.35)
    _rule(s1, 0.54, 6.18, 6.1, RGB_NAVY, 1.4)
    _tb(s1, 0.54, 6.30, 6.1, 0.30, "“Where Braille Meets the Digital Classroom”", "Noto Serif Ethiopic", 13.5, True, RGB_NAVY)
    _tb(s1, 0.54, 6.64, 6.2, 0.34, BRAILLE_TAGLINE, "Poppins", 11, False, RGB_NAVY, name="diagram_label")

    _frame_box(s1, 7.62, 0.52, 5.22, 4.42, fill_rgb=RGB_WHITE)
    _tb(s1, 7.82, 0.42, 3.4, 0.24, "BB1 PRODUCTION HARDWARE", "Poppins", 9, True, RGB_ORANGE_HI, name="diagram_label")
    _pic_fit(s1, "bb1/hero-device.png", 7.80, 0.84, 4.86, 3.55, alt="BrailleBridge BB1 Production Keyboard")
    _tb(s1, 7.72, 4.54, 5.02, 0.28, "6-Dot Perkins Layout · Outemu Red · ESP32 BLE + USB", "Poppins", 9.5, False, RGB_SLATE, PP_ALIGN.CENTER, name="diagram_label")
    _rule(s1, 7.62, 5.22, 5.22, RGB_NAVY, 1.6)
    for idx, (v, lbl) in enumerate([("~$12", "Parts BOM"), ("$30", "Retail List"), ("100+", "Peak WPM")]):
        bx = 7.66 + idx * 1.74
        _tb(s1, bx, 5.36, 1.65, 0.52, v, "Poppins", 28, True, RGB_ORANGE_HI)
        _tb(s1, bx, 5.92, 1.65, 0.28, lbl, "Poppins", 10.5, True, RGB_NAVY, name="diagram_label")
    _rule(s1, 7.62, 6.34, 5.22, RGB_NAVY, 1.6)
    _tb(s1, 7.62, 6.96, 3.8, 0.28, "Samin Yeasar · Solez-ai · Bangladesh", "Poppins", 10, False, RGB_SLATE, name="footer_source")
    _tb(s1, 11.65, 6.96, 1.20, 0.28, "01 / 15", "Poppins", 10, True, RGB_NAVY, PP_ALIGN.RIGHT, name="slide_num")
    s1.notes_slide.notes_text_frame.text = SPEAKER_NOTES[1]

    # SLIDE 2: ASYMMETRIC NAVY SIDEBAR + 2x2 ARCHITECTURAL STATS
    s2 = prs.slides.add_slide(blank)
    _set_bg(s2, RGB_PAPER, "grids/grid_light.png")
    _rect(s2, 0, 0, 4.52, 7.5, fill_rgb=RGB_NAVY)
    ng2 = s2.shapes.add_picture(str(asset_path("grids/grid_navy_patchwork.png")), Inches(0), Inches(0), width=Inches(4.52), height=Inches(7.5))
    ng2.name = "graph_grid_navy_sidebar"
    _rect(s2, 0.42, 0.48, 0.09, 0.09, fill_rgb=RGB_ORANGE_HI)
    _tb(s2, 0.58, 0.40, 3.6, 0.28, "01 · THE PROBLEM", "Poppins", 11, True, RGB_ORANGE_HI, name="kicker")
    _tb(s2, 0.42, 0.84, 3.7, 1.15, "A stranger writes\ntheir exam.", "Noto Serif Ethiopic", 32, True, RGB_WHITE, line_spacing=1.08, name="slide_title")
    _rect(s2, 0.42, 2.15, 0.85, 0.05, fill_rgb=RGB_ORANGE_HI)
    _tb(s2, 0.42, 2.38, 3.7, 2.00, "Most blind students still dictate exam answers aloud to a sighted scribe.\n\nPrivacy, pace, and accuracy go to someone else—and sighted teachers cannot mark embossed Braille.", "Poppins", 12.5, False, RGB_SOFT_WHITE, line_spacing=1.42)
    _pic_fit(s2, "decor/braille_matrix_white.png", 0.42, 5.18, 2.20, 0.55, alt="Tactile Braille Pattern")
    _rule(s2, 0.42, 5.92, 3.65, RGB_SOFT_WHITE, 1.0)
    _tb(s2, 0.42, 6.06, 3.65, 0.46, "11.94M", "Poppins", 26, True, RGB_ORANGE_HI, name="diagram_label")
    _tb(s2, 0.42, 6.56, 3.65, 0.55, "blind in South Asia · $411B annual global productivity loss", "Poppins", 10.5, False, RGB_SOFT_WHITE, name="diagram_label")

    _tb(s2, 4.92, 0.42, 6.3, 0.55, "2.2B Vision Impaired. Under 10% Read Braille.", "Noto Serif Ethiopic", 25, True, RGB_NAVY, underline=True, name="slide_title")
    _pic_fit(s2, "logos/logo-braille.png", 11.35, 0.36, 1.45, 0.50, alt="BrailleBridge Official Logo")
    boxes2 = [
        (4.92, 1.45, "92.96%", "Lack study materials", "Surveyed visually impaired students in Bangladesh"),
        (8.98, 1.45, "75.36%", "Cost barrier", "Cite assistive hardware price as primary blocker"),
        (4.92, 4.10, "91.55%", "No trained teacher", "Severe shortage of Braille-literate educators"),
        (8.98, 4.10, "≥2.2B", "Vision impaired globally", "4× higher prevalence in low- & middle-income nations"),
    ]
    for bx, by, num, ttl, cap in boxes2:
        _frame_box(s2, bx, by, 3.82, 2.30, fill_rgb=RGB_WHITE)
        _tb(s2, bx + 0.24, by + 0.22, 3.3, 0.78, num, "Poppins", 40, True, RGB_ORANGE_HI)
        _tb(s2, bx + 0.24, by + 1.12, 3.3, 0.36, ttl, "Poppins", 14, True, RGB_NAVY)
        _tb(s2, bx + 0.24, by + 1.52, 3.3, 0.55, cap, "Poppins", 10.5, False, RGB_SLATE, name="diagram_label")
    _rule(s2, 4.92, 6.92, 7.88, RGB_RULE_LIGHT, 0.75)
    _tb(s2, 4.92, 7.00, 6.8, 0.28, "Sources: WHO (2026); GBD 2020 / VLEG; NFB (2009); TBS / BBS-UNICEF (Apr 2025).", "Poppins", 8.8, False, RGB_SLATE, name="footer_source")
    _tb(s2, 11.75, 7.00, 1.05, 0.28, "02 / 15", "Poppins", 9.5, True, RGB_NAVY, PP_ALIGN.RIGHT, name="slide_num")
    s2.notes_slide.notes_text_frame.text = SPEAKER_NOTES[2]

    # SLIDE 3: WHAT IS BRAILLEBRIDGE (01-04 Badges + Flow Ribbon)
    s3 = prs.slides.add_slide(blank)
    _hdr_ftr(s3, SPEAKER_NOTES[3], "02 · The Solution", "What is BrailleBridge", "02",
             "Source: BrailleBridge Production v2.1 Firmware & BrailleBridge_v12.exe Offline Desktop Suite.", "03 / 15")
    steps3 = [
        ("01", "Press", "Six-dot tactile chord on silent Outemu Red keys.", False, False),
        ("02", "Translate", "ESP32 decodes English & Bangla—0 ms wait.", True, True),
        ("03", "Send", "Compact packets stream over BLE NUS or USB.", False, False),
        ("04", "Read", "Live plain-text student tabs—no Braille needed.", True, True),
    ]
    for i, (num, title, desc, right, org) in enumerate(steps3):
        y = 1.48 + i * 1.05
        if not right:
            _corner_badge(s3, 0.60, y, num, orange=org)
            _tb(s3, 1.32, y - 0.04, 4.8, 0.34, title, "Poppins", 16.5, True, RGB_NAVY)
            _tb(s3, 1.32, y + 0.30, 4.8, 0.45, desc, "Poppins", 11.5, False, RGB_NAVY)
        else:
            _tb(s3, 0.60, y - 0.04, 4.8, 0.34, title, "Poppins", 16.5, True, RGB_NAVY, PP_ALIGN.RIGHT)
            _tb(s3, 0.60, y + 0.30, 4.8, 0.45, desc, "Poppins", 11.5, False, RGB_NAVY, PP_ALIGN.RIGHT)
            _corner_badge(s3, 5.56, y, num, orange=org)
    _frame_box(s3, 6.62, 1.48, 6.12, 4.18, fill_rgb=RGB_WHITE)
    _tb(s3, 6.82, 1.38, 3.4, 0.24, "TWO LANGUAGES · ONE DEVICE", "Poppins", 9, True, RGB_ORANGE_HI, name="diagram_label")
    _pic_fit(s3, "bb1/device-top-refined.png", 6.82, 1.72, 5.72, 3.10, alt="BrailleBridge BB1 Top Six-Dot Key Layout")
    _rect(s3, 7.15, 5.02, 5.06, 0.40, fill_rgb=RGB_NAVY)
    _tb(s3, 7.15, 5.07, 5.06, 0.32, "Dots 4+5+6 switches English (Grade 1) ↔ Bangla (Bharati)", "Poppins", 10.5, True, RGB_WHITE, PP_ALIGN.CENTER, name="diagram_label")
    # Bottom signal flow ribbon
    _rect(s3, 0.58, 5.96, 12.17, 0.68, fill_rgb=RGB_NAVY)
    _rect(s3, 0.58, 5.96, 0.09, 0.68, fill_rgb=RGB_ORANGE_HI)
    _tb(s3, 0.84, 6.14, 11.75, 0.34, "01  8 Mechanical Keys    →    02  ESP32 6-Bit Engine    →    03  BLE NUS / USB 115200    →    04  Multi-Student Teacher Screen", "Poppins", 12, True, RGB_WHITE, PP_ALIGN.CENTER, name="diagram_label")

    # SLIDE 4: WHY IT BEATS ALTERNATIVES (YES/NO Stamps + Navy Scenario Panel)
    s4 = prs.slides.add_slide(blank)
    _hdr_ftr(s4, SPEAKER_NOTES[4], "03 · Competitive Edge", "Why it beats the alternatives", "03",
             "Sources: BrailleBridge BOM (2026); published list prices (Perkins, Orbit Research, APH/HumanWare).", "04 / 15")
    tbl4 = s4.shapes.add_table(6, 5, Inches(0.58), Inches(1.48), Inches(7.95), Inches(4.25)).table
    for ci, cw in enumerate([2.15, 1.60, 1.50, 1.35, 1.35]):
        tbl4.columns[ci].width = Inches(cw)
    s4_data = [
        ["Device", "Price", "Teacher View", "Class View", "Bangla"],
        ["Perkins SMART", "$1,895", "1 student", "NO", "NO"],
        ["Orbit Writer", "$149*", "PARTLY", "NO", "NO"],
        ["Mantis Q40", "$1,995+", "NO", "NO", "NO"],
        ["Perkins Classic", "$810", "NO", "NO", "NO"],
        ["BrailleBridge 1", "$30 (~$12)", "YES", "YES", "YES"],
    ]
    for ri, rdata in enumerate(s4_data):
        for ci, val in enumerate(rdata):
            cell = tbl4.cell(ri, ci)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER if ci >= 2 else PP_ALIGN.LEFT
            r = p.add_run()
            r.text = val
            r.font.name = "Poppins"
            r.font.size = Pt(11.5 if ri == 0 else (11 if ci >= 2 else 12.5))
            r.font.bold = True
            if ri > 0 and ci >= 2:
                cell.fill.solid()
                cell.fill.fore_color.rgb = RGB_ORANGE_HI if val in ("YES", "PARTLY", "1 student") else RGB_NAVY
                r.font.color.rgb = RGB_WHITE
            else:
                cell.fill.background()
                r.font.color.rgb = RGB_ORANGE_HI if (ri == 5 and ci == 1) else RGB_NAVY
    _tb(s4, 0.58, 5.92, 7.95, 0.34, "● Real 6-key Braille    ● No student phone    ● Offline exam mode    ● Apache 2.0 repairable", "Poppins", 10.5, True, RGB_NAVY, name="diagram_label")
    _tb(s4, 0.58, 6.30, 7.95, 0.28, "*Orbit Writer requires a separate smartphone or computer for visual output.", "Poppins", 9.5, False, RGB_SLATE, name="diagram_label")

    _frame_box(s4, 8.82, 1.48, 3.92, 5.15, fill_rgb=RGB_NAVY, border_rgb=RGB_NAVY)
    _tb(s4, 9.08, 1.70, 3.4, 0.28, "SCENARIO · ONE EXAM HALL", "Poppins", 10, True, RGB_ORANGE_HI, name="diagram_label")
    _tb(s4, 9.08, 2.00, 3.4, 0.44, "30 Blind Students", "Noto Serif Ethiopic", 20, True, RGB_WHITE, underline=True)
    _tb(s4, 9.08, 2.58, 3.4, 0.96, "63×", "Poppins", 54, True, RGB_ORANGE_HI)
    _tb(s4, 9.08, 3.60, 3.4, 0.36, "Cheaper than Perkins SMART", "Poppins", 12, True, RGB_SOFT_WHITE)
    _rule(s4, 9.08, 4.12, 3.4, RGB_SOFT_WHITE, 0.75)
    _tb(s4, 9.08, 4.28, 3.4, 1.15, "30× Perkins SMART:   $56,850\n30× BrailleBridge (retail):  $900\n30× BrailleBridge (parts):   $360", "Poppins", 11.5, True, RGB_WHITE, line_spacing=1.55, name="diagram_label")
    _pic_fit(s4, "decor/braille_matrix_white.png", 10.85, 5.92, 1.65, 0.44, alt="Decorative Braille Motif")

    # SLIDE 5: HARDWARE CRAFT & $12 BOM
    s5 = prs.slides.add_slide(blank)
    _hdr_ftr(s5, SPEAKER_NOTES[5], "04 · Hardware Craft", "180 × 80 mm Wedge. Zero Screws to Service.", "04",
             "Source: BrailleBridge BB1 CAD & Verified $11.70 Parts BOM (canonical_specs.json, 2026).", "05 / 15")
    _frame_box(s5, 0.58, 1.48, 6.45, 5.16, fill_rgb=RGB_WHITE)
    _stamp(s5, 1.25, 1.66, 1.55, 0.30, "180 × 80 mm", orange=False)
    _stamp(s5, 2.95, 1.66, 1.45, 0.30, "7.1° WEDGE", orange=False)
    _stamp(s5, 4.55, 1.66, 1.65, 0.30, "ZERO SCREWS", orange=True)
    _pic_fit(s5, "bb1/shot-02-angle-wedge.png", 0.78, 2.08, 6.05, 2.15, alt="BB1 Ergonomic Wedge")
    _pic_fit(s5, "bb1/shot-09-bottom-bay.png", 0.78, 4.30, 6.05, 2.15, alt="BB1 Tool-Free 4xAA Hatch")

    _tb(s5, 7.35, 1.52, 5.35, 0.36, "Verified Parts BOM (~$12 USD)", "Poppins", 15, True, RGB_NAVY, underline=True)
    _hair_table(s5, 7.35, 1.98, 5.38, [
        ["ESP32 DevKit (38-pin Wi-Fi + BLE)", "$5.00"],
        ["8× Outemu Red linear switches", "$3.00"],
        ["3D-printed keycaps & PLA shell", "$2.20"],
        ["BB1 v4 PCB, 1N5819 diodes & headers", "$1.50"],
        ["Total Verified Parts BOM", "$11.70"],
    ], [3.98, 1.40], font_sz=12, header=False)
    for idx, (t, d) in enumerate([
        ("Tool-Free Shell", "Snap-fit housing opens in seconds"),
        ("Silent Switches", "45g Outemu Red for quiet exams"),
        ("Hinged 4×AA Bay", "Local batteries or 3–16V buck-boost"),
    ]):
        rx = 7.35 + idx * 1.82
        _rect(s5, rx, 4.82, 1.72, 1.78, fill_rgb=RGB_WHITE, line_rgb=RGB_RULE_LIGHT, line_pt=0.75)
        _rect(s5, rx, 4.82, 1.72, 0.06, fill_rgb=RGB_ORANGE_HI)
        _tb(s5, rx + 0.10, 4.98, 1.52, 0.38, t, "Poppins", 11, True, RGB_NAVY, name="diagram_label")
        _tb(s5, rx + 0.10, 5.42, 1.52, 1.05, d, "Poppins", 10, False, RGB_SLATE, name="diagram_label")

    # SLIDE 6: CORE FIRMWARE (DEEP MIDNIGHT NAVY PATCHWORK!)
    s6 = prs.slides.add_slide(blank)
    _hdr_ftr(s6, SPEAKER_NOTES[6], "05 · Core Firmware", "0 ms Wait · 100+ WPM · Bilingual", "05",
             "Source: braile/braile.ino v2.1 (2026-11-20) & BBKeyboard.cpp; Apache 2.0 Open-Core.", "06 / 15", dark=True)
    for i, (num, cap) in enumerate([("15 ms", "Per-key debounce"), ("0 ms", "Wait window"), ("252", "Mapped outputs"), ("100+", "Peak WPM")]):
        x = 0.58 + i * 3.08
        _rect(s6, x, 1.56, 0.06, 1.25, fill_rgb=RGB_ORANGE_HI)
        _tb(s6, x + 0.18, 1.52, 2.75, 0.82, num, "Poppins", 42, True, RGB_ORANGE_HI)
        _tb(s6, x + 0.18, 2.40, 2.75, 0.42, cap, "Poppins", 12, False, RGB_SOFT_WHITE, name="diagram_label")
    _rect(s6, 0.58, 3.16, 12.17, 0.96, fill_rgb=RGB_NAVY_CARD, line_rgb=RGB_SOFT_WHITE, line_pt=0.75)
    for idx, (k, v) in enumerate([("01 · INPUT", "6 Dots + Shift"), ("02 · ENGINE", "Release Commit"), ("03 · DICTIONARY", "63 × 4 Layers"), ("04 · OUTPUT", "HID + NUS + USB")]):
        bx = 0.78 + idx * 3.02
        _tb(s6, bx, 3.26, 2.6, 0.24, k, "Poppins", 9.5, True, RGB_ORANGE_HI, name="diagram_label")
        _tb(s6, bx, 3.52, 2.7, 0.42, v, "Poppins", 13.5, True, RGB_WHITE, name="diagram_label")
        if idx < 3:
            _tb(s6, bx + 2.62, 3.40, 0.36, 0.42, "→", "Poppins", 18, True, RGB_ORANGE_HI, PP_ALIGN.CENTER, name="diagram_label")
    for idx, (k, ttl, body) in enumerate([
        ("SPEED BREAKTHROUGH", "Retired 180 ms Timer → Instant Commit", "Legacy 180 ms timer (~52 WPM cap) split slow fingers and blocked fast bursts. v2.1 fires on key release with a 5 s stuck-key guard."),
        ("DICTIONARY-DRIVEN ARCHITECTURE", "One Struct Runs Every Language", "Four live layers: English, Bharati Bangla (52 entries), Shift digits/math, and 10 Bangla vowel matras—zero firmware rewrite per script."),
    ]):
        px = 0.58 + idx * 6.22
        _frame_box(s6, px, 4.46, 5.95, 2.15, fill_rgb=RGB_NAVY_CARD, border_rgb=RGB_SOFT_WHITE)
        _tb(s6, px + 0.24, 4.64, 5.45, 0.26, k, "Poppins", 9.5, True, RGB_ORANGE_HI, name="diagram_label")
        _tb(s6, px + 0.24, 4.92, 5.45, 0.36, ttl, "Poppins", 14.5, True, RGB_WHITE)
        _tb(s6, px + 0.24, 5.36, 5.45, 1.05, body, "Poppins", 11.5, False, RGB_SOFT_WHITE, line_spacing=1.35)

    # SLIDE 7: PRODUCTION PCB V4
    s7 = prs.slides.add_slide(blank)
    _hdr_ftr(s7, SPEAKER_NOTES[7], "06 · Production PCB v4", "71 Pins, 0 DRC Errors — Ready for Scale", "06",
             "Source: hardware/bb1_wiring_board_v4/FINAL_REPORT_v4.md & bb1_wiring_board_v4_pins.csv.", "07 / 15")
    _frame_box(s7, 0.58, 1.48, 6.28, 5.16, fill_rgb=RGB_KICAD, border_rgb=RGB_NAVY)
    kc7 = s7.shapes.add_picture(str(asset_path("decor/kicad_canvas_overlay.png")), Inches(0.58), Inches(1.48), width=Inches(6.28), height=Inches(5.16))
    kc7.name = "kicad_canvas_overlay"
    _rect(s7, 0.78, 1.36, 3.85, 0.26, fill_rgb=RGB_KICAD, line_rgb=RGB_ORANGE_HI, line_pt=0.75)
    _tb(s7, 0.84, 1.37, 3.74, 0.24, "KICAD 10 VERIFIED · JLCPCB GERBERS READY", "Poppins", 8.8, True, RGB_ORANGE_HI, PP_ALIGN.CENTER, name="diagram_label")
    _pic_fit(s7, "pcb/view_iso_3d.png", 0.76, 1.85, 2.88, 3.45, alt="BB1 v4 3D Isometric")
    _pic_fit(s7, "pcb/view_esp32_3d.png", 3.80, 1.85, 2.88, 3.45, alt="BB1 v4 ESP32 and Pololu S9V11F5")
    _tb(s7, 0.76, 5.40, 2.88, 0.30, "2-Layer FR-4 · 66 × 52 × 1.2 mm", "Poppins", 9.5, False, RGB_SOFT_WHITE, PP_ALIGN.CENTER, name="diagram_label")
    _tb(s7, 3.80, 5.40, 2.88, 0.30, "38-pin ESP32 + Pololu S9V11F5", "Poppins", 9.5, False, RGB_SOFT_WHITE, PP_ALIGN.CENTER, name="diagram_label")
    _tb(s7, 0.76, 6.00, 5.92, 0.34, "J2.19 = VIN   ·   31 Vias (27 GND)   ·   15 Nets   ·   HASL Lead-Free", "Poppins", 10, True, RGB_WHITE, PP_ALIGN.CENTER, name="diagram_label")

    _rect(s7, 7.18, 1.56, 0.06, 1.15, fill_rgb=RGB_ORANGE_HI)
    _tb(s7, 7.36, 1.48, 2.4, 0.76, "0", "Poppins", 42, True, RGB_ORANGE_HI)
    _tb(s7, 7.36, 2.28, 2.4, 0.42, "ERC / DRC / Parity Errors", "Poppins", 11, True, RGB_NAVY, name="diagram_label")
    _rect(s7, 10.05, 1.56, 0.06, 1.15, fill_rgb=RGB_ORANGE_HI)
    _tb(s7, 10.22, 1.48, 2.5, 0.76, "3–16V", "Poppins", 38, True, RGB_ORANGE_HI)
    _tb(s7, 10.22, 2.28, 2.5, 0.42, "JP1 Universal Input", "Poppins", 11, True, RGB_NAVY, name="diagram_label")
    _hair_table(s7, 7.18, 3.00, 5.56, [
        ["Subsystem", "Verified v4 Specification"],
        ["Mode A (JP1 1–2)", "4×AA direct bypass (max 6.5 V)"],
        ["Mode B (JP1 2–3)", "J5 Pololu S9V11F5 (3–16 V → 5 V / 1.5 A)"],
        ["Protection", "Dual 1N5819 (reverse + USB back-feed)"],
        ["Switch GPIOs", "D1=14, D2=12*, D3=13, D4=27, D5=26, D6=25, SP=33, SH=32"],
        ["Manufacturing", "JLCPCB Gerbers, Drill, BOM & STEP complete"],
    ], [1.95, 3.61], font_sz=10.5, header=True)

    # SLIDE 8: LIVE CLASSROOM & EXAM MODE
    s8 = prs.slides.add_slide(blank)
    _hdr_ftr(s8, SPEAKER_NOTES[8], "07 · Live Classroom Demo", "One Exam Hall: 30 Students for $900 vs. $56,850", "07",
             "Sources: braille-desktop/relay.py & BrailleBridge_v12.exe; 30 × $1,895 Perkins SMART = $56,850.", "08 / 15")
    _frame_box(s8, 0.58, 1.48, 6.26, 5.16, fill_rgb=RGB_WHITE)
    _tb(s8, 0.78, 1.38, 4.5, 0.24, "OFFLINE DESKTOP · BRAILLEBRIDGE_V12.EXE", "Poppins", 9, True, RGB_ORANGE_HI, name="diagram_label")
    _pic_fit(s8, "desktop/light_teacher.png", 0.76, 1.72, 5.90, 4.30, alt="BrailleBridge_v12.exe Teacher View")
    _tb(s8, 0.76, 6.14, 5.90, 0.30, "Isolated per-student document tabs · BLE NUS or 115200-baud USB Serial", "Poppins", 9.5, False, RGB_SLATE, PP_ALIGN.CENTER, name="diagram_label")

    _pic_fit(s8, "charts/chart_class30_cost.png", 7.08, 1.50, 5.68, 3.45, alt="30-Student Exam Hall Cost Chart")
    _rect(s8, 7.12, 5.18, 5.62, 1.46, fill_rgb=RGB_NAVY)
    _rect(s8, 7.12, 5.18, 0.09, 1.46, fill_rgb=RGB_ORANGE_HI)
    _stamp(s8, 7.36, 5.34, 0.80, 0.30, "LIVE", orange=True)
    _tb(s8, 8.28, 5.32, 4.30, 0.34, "Multi-ESP32 Parallel Classroom Demo", "Poppins", 13, True, RGB_WHITE)
    _tb(s8, 7.36, 5.74, 5.20, 0.78, "BrailleBridge 2 & BrailleBridge 3 stream concurrently into isolated tabs—zero cloud, local export, silent exam typing.", "Poppins", 11, False, RGB_SOFT_WHITE, line_spacing=1.35)

    # SLIDE 9: SOFTWARE SUITE
    s9 = prs.slides.add_slide(blank)
    _hdr_ftr(s9, SPEAKER_NOTES[9], "08 · Software Suite", "Offline Desktop, Android & Web Console", "08",
             "Source: braille-desktop/main.py, Android Companion (Kotlin/Compose) & solez.vercel.app Web Console.", "09 / 15")
    _frame_box(s9, 0.58, 1.48, 5.92, 3.56, fill_rgb=RGB_WHITE)
    _tb(s9, 0.78, 1.38, 4.4, 0.24, "LEARN MODE · FREEPLAY & CHORD LOOKUP", "Poppins", 9, True, RGB_ORANGE_HI, name="diagram_label")
    _pic_fit(s9, "desktop/light_learn.png", 0.74, 1.66, 5.60, 3.24, alt="BrailleBridge Learn Mode")
    _frame_box(s9, 6.82, 1.48, 5.92, 3.56, fill_rgb=RGB_WHITE)
    _tb(s9, 7.02, 1.38, 4.4, 0.24, "OFFLINE EXPORTS · DOCUMENT READER", "Poppins", 9, True, RGB_ORANGE_HI, name="diagram_label")
    _pic_fit(s9, "desktop/light_exports.png", 6.98, 1.66, 5.60, 3.24, alt="BrailleBridge Exports Mode")

    for idx, (k, ttl, d, bar_col) in enumerate([
        ("WINDOWS DESKTOP", "BrailleBridge_v12.exe", "Multi-student tabs, 100–300% SAPI voice boost & offline .txt export.", RGB_NAVY),
        ("ANDROID COMPANION", "Kotlin / Jetpack Compose", "BLE NUS pairing, live typing & offline 128-language translation.", RGB_NAVY),
        ("WEB CONSOLE", "solez.vercel.app", "Zero-install Chrome Web Serial / Web Bluetooth teacher console.", RGB_ORANGE_HI),
    ]):
        px = 0.58 + idx * 4.14
        _rect(s9, px, 5.30, 3.88, 1.35, fill_rgb=RGB_WHITE, line_rgb=RGB_RULE_LIGHT, line_pt=0.75)
        _rect(s9, px, 5.30, 0.08, 1.35, fill_rgb=bar_col)
        _tb(s9, px + 0.20, 5.40, 3.55, 0.24, k, "Poppins", 9, True, RGB_ORANGE_HI, name="diagram_label")
        _tb(s9, px + 0.20, 5.64, 3.55, 0.30, ttl, "Poppins", 13, True, RGB_NAVY, name="diagram_label")
        _tb(s9, px + 0.20, 5.98, 3.55, 0.58, d, "Poppins", 10.5, False, RGB_SLATE, name="diagram_label")

    # SLIDE 10: DEDICATED FIELD VALIDATION (PARTNER LOGOS ISOLATED HERE!)
    s10 = prs.slides.add_slide(blank)
    _hdr_ftr(s10, SPEAKER_NOTES[10], "09 · Field Validation", "Field-Tested with BERDO & Dhaka University", "09",
             "*BERDO organizational reports (youtu.be/4cl6KOXK6Is); DU benchmark vs. Perkins Brailler (youtu.be/cBVkKMnPTk8).", "10 / 15")
    _rect(s10, 0.58, 1.48, 12.17, 1.15, fill_rgb=RGB_WHITE)
    _rule(s10, 0.58, 1.48, 12.17, RGB_NAVY, 1.6)
    _pic_fit(s10, "logos/partners/berdo-new-logo-Z-1.png", 0.80, 1.62, 2.75, 0.86, alt="BERDO Official Logo")
    _pic_fit(s10, "logos/partners/ekushey", 4.18, 1.58, 1.40, 0.94, alt="Ekushey Padak Award Emblem")
    _pic_fit(s10, "logos/partners/du-logo.png", 6.48, 1.58, 1.40, 0.94, alt="Dhaka University Official Logo")
    _pic_fit(s10, "logos/partners/sightsavers-logo.png", 8.88, 1.62, 3.40, 0.86, alt="Sightsavers Official Logo")
    _rule(s10, 0.58, 2.63, 12.17, RGB_NAVY, 1.6)

    _frame_box(s10, 0.58, 2.80, 5.92, 2.98, fill_rgb=RGB_WHITE)
    _tb(s10, 0.80, 2.90, 5.45, 0.32, "BERDO — Mirpur, Dhaka", "Poppins", 14.5, True, RGB_NAVY, underline=True)
    _hair_table(s10, 0.80, 3.30, 5.48, [
        ["Founded", "1991 · Md. Saidul Huq"],
        ["National Honors", "2026 Independence · 2023 Ekushey"],
        ["Braille Reach*", "15,118 students · 2,012 trained"],
    ], [1.95, 3.53], font_sz=10.8, header=False)
    _rect(s10, 0.80, 4.74, 0.88, 0.88, fill_rgb=RGB_WHITE, line_rgb=RGB_NAVY, line_pt=1.2)
    _pic_fit(s10, "decor/qr_berdo_video.png", 0.84, 4.78, 0.80, 0.80, alt="Scan QR for BERDO Field Test Video")
    _tb(s10, 1.82, 4.80, 4.46, 0.24, "SCAN QR OR CLICK TO WATCH VIDEO", "Poppins", 8.8, True, RGB_SLATE, name="diagram_label")
    _rect(s10, 1.82, 5.08, 4.46, 0.46, fill_rgb=RGB_ORANGE_HI)
    _tb(s10, 1.86, 5.16, 4.38, 0.30, "▶ BERDO Field Test · youtu.be/4cl6KOXK6Is", "Poppins", 10, True, RGB_WHITE, PP_ALIGN.CENTER, name="diagram_label", url="https://youtu.be/4cl6KOXK6Is")

    _frame_box(s10, 6.82, 2.80, 5.92, 2.98, fill_rgb=RGB_WHITE)
    _tb(s10, 7.04, 2.90, 5.45, 0.32, "Dhaka University & Sightsavers", "Poppins", 14.5, True, RGB_NAVY, underline=True)
    _hair_table(s10, 7.04, 3.30, 5.48, [
        ["Facility", "Central Library Resource Centre"],
        ["Co-Sponsored", "DU Library & Sightsavers (Est. 2007)"],
        ["Validation", "Side-by-side vs. Perkins Brailler"],
    ], [1.95, 3.53], font_sz=10.8, header=False)
    _rect(s10, 7.04, 4.74, 0.88, 0.88, fill_rgb=RGB_WHITE, line_rgb=RGB_NAVY, line_pt=1.2)
    _pic_fit(s10, "decor/qr_du_video.png", 7.08, 4.78, 0.80, 0.80, alt="Scan QR for Dhaka University Field Test Video")
    _tb(s10, 8.06, 4.80, 4.46, 0.24, "SCAN QR OR CLICK TO WATCH VIDEO", "Poppins", 8.8, True, RGB_SLATE, name="diagram_label")
    _rect(s10, 8.06, 5.08, 4.46, 0.46, fill_rgb=RGB_ORANGE_HI)
    _tb(s10, 8.10, 5.16, 4.38, 0.30, "▶ DU & Sightsavers · youtu.be/cBVkKMnPTk8", "Poppins", 10, True, RGB_WHITE, PP_ALIGN.CENTER, name="diagram_label", url="https://youtu.be/cBVkKMnPTk8")

    _rect(s10, 0.58, 5.92, 12.17, 0.72, fill_rgb=RGB_NAVY)
    _rect(s10, 0.58, 5.92, 0.09, 0.72, fill_rgb=RGB_ORANGE_HI)
    _tb(s10, 0.84, 6.12, 11.7, 0.32, "WHAT FIELD TESTING CHANGED:    (1) Silent Outemu Red keys    ·    (2) Tool-free 4×AA hatch    ·    (3) 0 ms release-commit engine", "Poppins", 11.5, True, RGB_WHITE, name="diagram_label")

    # SLIDE 11: BUSINESS MODEL
    s11 = prs.slides.add_slide(blank)
    _hdr_ftr(s11, SPEAKER_NOTES[11], "10 · Business Model", "$30 Retail Funds 1 Free Unit per 1.9 Sold", "10",
             "Source: BrailleBridge Business Model (2026) — planning targets to be validated in supervised pilots.", "11 / 15")
    _tb(s11, 0.58, 1.50, 5.4, 0.34, "Where each $30 retail unit goes", "Poppins", 15, True, RGB_NAVY, underline=True)
    _hair_table(s11, 0.58, 1.96, 5.55, [
        ["Retail List Price", "$30.00"],
        ["Landed Unit Cost (~$12 parts)", "-$15.00"],
        ["Impact Fund (70% of surplus)", "$10.50"],
        ["Team Margin (30% of surplus)", "$4.50"],
        ["Sponsor a Classroom (10 units)", "$200 ($0 margin)"],
    ], [3.65, 1.90], font_sz=12, header=False)
    _rect(s11, 0.58, 4.46, 5.55, 0.78, fill_rgb=RGB_ORANGE_HI)
    _tb(s11, 0.72, 4.56, 5.26, 0.60, "1.9 Paid = 1 Free Rural Unit · Ring-fenced NGO fund covers $20 ($15 build + $5 logistics & training)", "Poppins", 10.8, True, RGB_WHITE, name="diagram_label")
    _pic_fit(s11, "charts/chart_buy_to_give_3yr.png", 6.45, 1.48, 6.30, 3.85, alt="3-Year Buy-to-Give Scaling Chart")

    _rect(s11, 0.58, 5.66, 12.17, 0.96, fill_rgb=RGB_WHITE)
    _rule(s11, 0.58, 5.66, 12.17, RGB_NAVY, 1.6)
    _rule(s11, 0.58, 6.62, 12.17, RGB_NAVY, 1.6)
    for idx, (v, l, org) in enumerate([
        ("7,500", "3-Yr Paid Units", False),
        ("3,543", "Free Rural Units", True),
        ("$213,750", "3-Yr Revenue ($28.50 ASP)", False),
        ("$70,875", "Ring-Fenced Impact Fund", True),
    ]):
        px = 0.76 + idx * 3.04
        _tb(s11, px, 5.76, 2.85, 0.44, v, "Poppins", 22, True, RGB_ORANGE_HI if org else RGB_NAVY, name="diagram_label")
        _tb(s11, px, 6.24, 2.85, 0.28, l, "Poppins", 10, False, RGB_SLATE, name="diagram_label")

    # SLIDE 12: REGIONAL SCALE (22 COUNTRIES + NEW APAC BAR CHART!)
    s12 = prs.slides.add_slide(blank)
    _hdr_ftr(s12, SPEAKER_NOTES[12], "11 · Regional Scale", "210.9M Blind & MSVI Across 22 APAC Economies", "11",
             "Sources: IAPB Vision Atlas / GBD 2020; World Bank (2025); HKSAR C&SD No. 63; WIPO Marrakesh Treaty.", "12 / 15")
    for i, (num, cap) in enumerate([("210.9M", "APAC Blind + MSVI"), ("22", "Mapped Economies"), ("1 Array", "UTF-8 Script Localization")]):
        x = 0.58 + i * 4.14
        _tb(s12, x, 1.44, 1.9, 0.65, num, "Poppins", 32, True, RGB_ORANGE_HI)
        _tb(s12, x + 1.85, 1.60, 2.15, 0.45, cap, "Poppins", 11.5, True, RGB_NAVY, name="diagram_label")
    _rule(s12, 0.58, 2.22, 12.17, RGB_RULE_LIGHT, 1.0)
    _frame_box(s12, 0.58, 2.46, 5.95, 4.18, fill_rgb=RGB_WHITE)
    _pic_fit(s12, "charts/chart_apac_markets.png", 0.72, 2.58, 5.68, 3.92, alt="Top 8 APAC Blind and MSVI Markets Chart")
    _hair_table(s12, 6.80, 2.46, 5.95, [
        ["Tier", "Economies", "Localization & Channel"],
        ["Tier 1 (Yr 1–2)", "BD, IN, ID, MY, PK", "Bharati / Malay / Urdu UTF-8 · Direct NGO packs"],
        ["Tier 2 (Yr 2–3)", "VN, TH, PH, LK, NP, MM, KH, LA", "1-array 6-dot UTF-8 · Sponsor-a-Classroom ($200/10)"],
        ["Tier 3 (Export)", "CN, HK, TW, SG, BN, JP, KR, AU, NZ", "UEB / Grade-1 retail ($30+) funds rural Impact Fund"],
    ], [1.42, 1.88, 2.65], font_sz=10.5, header=True)
    _rect(s12, 6.80, 5.56, 5.95, 1.08, fill_rgb=RGB_NAVY)
    _rect(s12, 6.80, 5.56, 0.08, 1.08, fill_rgb=RGB_ORANGE_HI)
    _tb(s12, 7.04, 5.72, 5.55, 0.80, "Universal Power Ready: JP1 4×AA bypass for off-grid rural schools + J5 3–16V buck-boost for rechargeable packs.", "Poppins", 11, False, RGB_SOFT_WHITE, line_spacing=1.35, name="diagram_label")

    # SLIDE 13: EXECUTION ROADMAP & OPEN-CORE IP (RICH CONNECTED 3-PHASE TIMELINE!)
    s13 = prs.slides.add_slide(blank)
    _hdr_ftr(s13, SPEAKER_NOTES[13], "12 · Execution & IP", "Open-Core Hardware. Disciplined 3-Phase Rollout.", "12",
             "Sources: BrailleBridge Business Model (2026), Research Paper (Apache 2.0) & BB1 PCB v4 Verification.", "13 / 15")
    _rect(s13, 1.10, 2.02, 11.10, 0.05, fill_rgb=RGB_ORANGE_HI)
    phases = [
        ("01", "MONTHS 0–3", "Pilot & Audit", True,
         "▪ Batch-assemble PCB v4 for BERDO & DU pilots\n▪ Certified Bangla Braille & NCTB STEM audit\n▪ Publish speed, accuracy & repair metrics"),
        ("02", "MONTHS 4–12", "Tier-1 APAC NGO Scale", False,
         "▪ Deliver 500 paid + 236 Impact Fund units (Yr 1)\n▪ Ship Hindi, Indonesian, Malay & Urdu arrays\n▪ Activate Sponsor-a-Classroom ($200/10) packs"),
        ("03", "YEAR 2–3", "Regional Scale & BB2 R&D", False,
         "▪ Scale to 7,362 Yr-3 units across Tier 2 & 3\n▪ Complete Mini V0 endurance & finger-force tests\n▪ Partner on 1× UKAAF 2.5 mm pitch R&D"),
    ]
    for idx, (num, tm, ttl, org, bullets) in enumerate(phases):
        px = 0.58 + idx * 4.14
        _frame_box(s13, px, 1.54, 3.88, 3.30, fill_rgb=RGB_WHITE)
        _corner_badge(s13, px + 0.22, 1.74, num, orange=org)
        _tb(s13, px + 1.45, 1.86, 2.25, 0.28, tm, "Poppins", 10, True, RGB_ORANGE_HI, PP_ALIGN.RIGHT, name="diagram_label")
        _tb(s13, px + 0.22, 2.46, 3.44, 0.36, ttl, "Poppins", 15, True, RGB_NAVY, underline=True)
        _tb(s13, px + 0.22, 2.94, 3.44, 1.76, bullets, "Poppins", 10.8, False, RGB_NAVY, line_spacing=1.42, name="diagram_label")

    # Bottom Split IP & Governance Architecture
    _rect(s13, 0.58, 5.14, 5.95, 1.52, fill_rgb=RGB_NAVY)
    _rect(s13, 0.58, 5.14, 0.09, 1.52, fill_rgb=RGB_ORANGE_HI)
    _tb(s13, 0.82, 5.26, 5.5, 0.24, "OPEN-CORE MOAT (APACHE 2.0)", "Poppins", 9.5, True, RGB_ORANGE_HI, name="diagram_label")
    _tb(s13, 0.82, 5.52, 5.5, 0.34, "Zero Vendor Lock-In for Rural Schools", "Poppins", 14, True, RGB_WHITE)
    _tb(s13, 0.82, 5.90, 5.5, 0.68, "Open PCB Gerbers, STL shells & firmware let local technicians repair keyboards with standard ESP32 & Outemu switches.", "Poppins", 10.5, False, RGB_SOFT_WHITE, name="diagram_label")

    _rect(s13, 6.80, 5.14, 5.95, 1.52, fill_rgb=RGB_WHITE, line_rgb=RGB_NAVY, line_pt=1.5)
    _rect(s13, 6.80, 5.14, 0.09, 1.52, fill_rgb=RGB_NAVY)
    _tb(s13, 7.04, 5.26, 5.5, 0.24, "BRAND, TRUST & GOVERNANCE", "Poppins", 9.5, True, RGB_ORANGE_HI, name="diagram_label")
    _tb(s13, 7.04, 5.52, 5.5, 0.34, "Audited Impact & Institutional Network", "Poppins", 14, True, RGB_NAVY)
    _tb(s13, 7.04, 5.90, 5.5, 0.68, "DPDT trademark filing planned; ring-fenced NGO Impact Fund, teacher training playbooks & BERDO/DU classroom credibility.", "Poppins", 10.5, False, RGB_SLATE, name="diagram_label")

    # SLIDE 14: WHAT'S NEXT — BRAILLEBRIDGE 2 (DEEP MIDNIGHT NAVY PATCHWORK MASTERPIECE!)
    s14 = prs.slides.add_slide(blank)
    _hdr_ftr(s14, SPEAKER_NOTES[14], "13 · What’s Next (R&D)", "BrailleBridge 2: a whole page of Braille", "13",
             "Honest R&D Stage: Mini V0 (3.6× scale, 5 actuators, ~$17–$25 parts) bench-assembled & PC-verified; 1× pitch & 40×25 tablet remain R&D.", "14 / 15", dark=True)
    _tb(s14, 0.58, 1.48, 6.00, 0.96, "Refreshable displays show one line and cost thousands. BB2 keeps every dot passive, held by friction—a shared writer lifts only what must rise, so cost follows the writer, not the dots.", "Poppins", 12, False, RGB_SOFT_WHITE, line_spacing=1.35)
    _tb(s14, 0.58, 2.52, 2.85, 0.72, "1,000", "Poppins", 40, True, RGB_ORANGE_HI)
    _tb(s14, 0.58, 3.24, 2.85, 0.32, "cells/page (6,000 dots)", "Poppins", 10.5, False, RGB_SOFT_WHITE, name="diagram_label")
    _tb(s14, 3.60, 2.52, 2.95, 0.72, "5", "Poppins", 40, True, RGB_ORANGE_HI)
    _tb(s14, 3.60, 3.24, 2.95, 0.32, "actuators (Mini V0 working)", "Poppins", 10.5, False, RGB_SOFT_WHITE, name="diagram_label")
    _pic_fit(s14, "charts/chart_bb2_actuators.png", 0.54, 3.62, 6.05, 2.15, alt="BB2 Actuator Reduction Chart")
    _tb(s14, 0.58, 5.88, 6.00, 0.78, "● 0 mW holding power — pages stay raised through load-shedding\n● 10 one-press book slots & offline local Wi-Fi library (concept)", "Poppins", 10.8, True, RGB_SOFT_WHITE, line_spacing=1.45, name="diagram_label")

    _stamp(s14, 6.88, 1.48, 1.25, 0.30, "EARLY R&D", orange=True)
    _tb(s14, 8.24, 1.50, 4.50, 0.30, "Mini V0 (3.6×) Bench-Verified · 1× Concept", "Poppins", 10, True, RGB_SOFT_WHITE, name="diagram_label")
    _frame_box(s14, 6.88, 1.88, 5.86, 2.75, fill_rgb=RGB_NAVY_CARD, border_rgb=RGB_SOFT_WHITE)
    _pic_fit(s14, "bb2/bb2_tablet_hero.png", 7.05, 1.98, 5.52, 2.55, alt="BB2 40x25 Tablet 3D Concept")
    _rect(s14, 6.88, 4.78, 2.84, 1.86, fill_rgb=RGB_NAVY_CARD, line_rgb=RGB_SOFT_WHITE, line_pt=0.75)
    _pic_fit(s14, "bb2/bb2_miniv0_bridge_top.png", 6.98, 4.88, 2.64, 1.32, alt="BB2 Mini V0 6x1 Top CAD View")
    _tb(s14, 6.92, 6.26, 2.76, 0.28, "Mini V0 6×1 CAD (36 pins)", "Poppins", 9, False, RGB_SOFT_WHITE, PP_ALIGN.CENTER, name="diagram_label")
    _rect(s14, 9.90, 4.78, 2.84, 1.86, fill_rgb=RGB_NAVY_CARD, line_rgb=RGB_SOFT_WHITE, line_pt=0.75)
    _pic_fit(s14, "bb2/bb2_pin_cross_section.png", 10.00, 4.88, 2.64, 1.32, alt="BB2 Passive Friction Pin Cross-Section")
    _tb(s14, 9.94, 6.26, 2.76, 0.28, "Friction-Held Pin Cross-Section", "Poppins", 9, False, RGB_SOFT_WHITE, PP_ALIGN.CENTER, name="diagram_label")

    # SLIDE 15: SIGNATURE BRIDGE ORANGE PATCHWORK CLOSING
    s15 = prs.slides.add_slide(blank)
    _set_bg(s15, RGB_ORANGE, "grids/grid_orange_patchwork.png")
    _tb(s15, 0.60, 0.42, 4.8, 0.30, "THANK YOU · QUESTIONS WELCOME", "Poppins", 11, True, RGB_NAVY, name="kicker")
    _pic_fit(s15, "decor/braille_matrix_orange.png", 5.85, 0.38, 1.65, 0.40, alt="Decorative Braille Matrix")
    _tb(s15, 11.40, 0.42, 1.30, 0.30, "15 / 15", "Poppins", 11, True, RGB_NAVY, PP_ALIGN.RIGHT, name="slide_num")
    _pic_fit(s15, "logos/logo-braille-on-orange.png", 4.55, 1.25, 4.25, 1.18, alt="BrailleBridge Official Logo")
    _tb(s15, 1.15, 2.70, 11.0, 1.75, "Let's put one on every\nblind student's desk.", "Noto Serif Ethiopic", 48, True, RGB_NAVY, PP_ALIGN.CENTER, line_spacing=1.05, name="slide_title")
    _tb(s15, 1.35, 4.62, 10.6, 0.52, "Private Braille exams for $30—not $1,895.", "Poppins", 17.5, True, RGB_WHITE, PP_ALIGN.CENTER)
    _rule(s15, 0.60, 5.75, 12.13, RGB_NAVY, 1.4)
    _tb(s15, 0.60, 5.90, 12.13, 0.36, "“Where Braille Meets the Digital Classroom”", "Noto Serif Ethiopic", 14.5, True, RGB_NAVY, PP_ALIGN.CENTER)
    _tb(s15, 0.60, 6.30, 12.13, 0.34, BRAILLE_TAGLINE, "Poppins", 12, False, RGB_NAVY, PP_ALIGN.CENTER, name="diagram_label")
    _tb(s15, 0.60, 6.72, 12.13, 0.32, "Samin Yeasar · Solez-ai · braile-bridge.vercel.app · github.com/Solez-ai/braille.bridge", "Poppins", 11.5, True, RGB_WHITE, PP_ALIGN.CENTER, name="footer_source")
    s15.notes_slide.notes_text_frame.text = SPEAKER_NOTES[15]

    prs.save(str(out_pptx))


def build_backup_pptx_deck(out_pptx: Path) -> None:
    """7 Standalone Q&A Backup Slides (A1-A7)."""
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # A1
    a1 = prs.slides.add_slide(blank)
    _hdr_ftr(a1, BACKUP_NOTES[1], "Q&A Backup A1 · Hardware Verification", "BB1 Wiring Board v4: 71-Pin Spec & Power", "A1",
             "Source: hardware/bb1_wiring_board_v4/FINAL_REPORT_v4.md & bb1_wiring_board_v4_pins.csv.", "Backup A1")
    _frame_box(a1, 0.58, 1.54, 5.72, 5.06, fill_rgb=RGB_KICAD, border_rgb=RGB_NAVY)
    kca1 = a1.shapes.add_picture(str(asset_path("decor/kicad_canvas_overlay.png")), Inches(0.58), Inches(1.54), width=Inches(5.72), height=Inches(5.06))
    kca1.name = "kicad_canvas_overlay_a1"
    _pic_fit(a1, "pcb/view_top_2d.png", 0.76, 1.72, 5.36, 4.30, alt="BB1 v4 2D Top Composite")
    _tb(a1, 0.76, 6.14, 5.36, 0.30, "66.0 × 52.0 × 1.2 mm · 2-Layer FR-4 · HASL Lead-Free", "Poppins", 10, False, RGB_SOFT_WHITE, PP_ALIGN.CENTER, name="diagram_label")
    _hair_table(a1, 6.60, 1.66, 6.15, [
        ["Parameter", "Verified Value"],
        ["ERC / DRC / Parity", "0 / 0 / 0 (0 ignored)"],
        ["Pins / Nets / Vias", "71 pins · 15 nets · 31 vias (27 GND)"],
        ["ESP32 Power Pin", "J2.19 = VIN (via D1 1N5819)"],
        ["Switch GPIOs", "D1=14, D2=12*, D3=13, D4=27, D5=26, D6=25, SP=33, SH=32"],
        ["Mode A (JP1 1–2)", "4×AA direct bypass (max 6.5 V)"],
        ["Mode B (JP1 2–3)", "J5 Pololu S9V11F5 (3–16 V → 5 V / 1.5 A)"],
        ["Protection", "D2 reverse-battery + D1 USB back-feed"],
    ], [2.15, 4.00], font_sz=11)

    # A2
    a2 = prs.slides.add_slide(blank)
    _hdr_ftr(a2, BACKUP_NOTES[2], "Q&A Backup A2 · Firmware Mathematics", "6-Bit Chording & Hamming-Distance Analysis", "A2",
             "Source: braile/braile.ino v2.1 & Technical Documentation Section 3.", "Backup A2")
    _hair_table(a2, 0.58, 1.66, 12.17, [
        ["Metric", "Value", "Engineering Impact"],
        ["Code Space", "2^6 - 1 = 63 chords", "252 outputs across 4 layers (EN, BN, Shift EN/Nums/Math, Shift BN Matras)"],
        ["Hamming-1 Pairs", "51 English pairs", "Guides future autocorrect; release-commit eliminates finger-skew splits"],
        ["Legacy Timer (Retired)", "180 ms + 50 ms (~52 WPM)", "Split slow fingers (>180 ms) & capped fast Perkins bursts"],
        ["Current v2.1 Engine", "15 ms debounce · 0 ms wait", "Fires immediately on release (>100 WPM peak); 5,000 ms stuck-key guard"],
        ["Live Timing Control", "DEBOUNCE:5..50 / WINDOW", "Tunable live over BLE NUS or USB; RESET_TIMING restores defaults"],
        ["Shift & Capital Logic", "Hold=Mod · Tap=BKSP", "Dot 6 alone cycles CAP_ONCE → CAP_LOCK → CAP_OFF"],
    ], [2.55, 2.85, 6.77], font_sz=11.5)

    # A3
    a3 = prs.slides.add_slide(blank)
    _hdr_ftr(a3, BACKUP_NOTES[3], "Q&A Backup A3 · Asia-Pacific Expansion", "22-Country Rollout Matrix (210.9M Blind + MSVI)", "A3",
             "Sources: IAPB Vision Atlas / GBD 2020; World Bank (2025); HKSAR C&SD No. 63; WIPO Marrakesh.", "Backup A3")
    _hair_table(a3, 0.58, 1.66, 12.17, [
        ["Tier", "Economies (22 Total)", "Script Family", "Go-To-Market & Power Fit"],
        ["Tier 1 (5)", "Bangladesh, India, Indonesia, Malaysia, Pakistan", "Bharati / Malay / Urdu", "Direct NGO & blind-school packs; JP1 4×AA or 5V module"],
        ["Tier 2 (8)", "Vietnam, Thailand, Philippines, Sri Lanka, Nepal, Myanmar, Cambodia, Laos", "Vietnamese / Thai / Sinhala / Devanagari / Khmer", "1-array UTF-8 localization; Sponsor-a-Classroom ($200/10)"],
        ["Tier 3 (9)", "China, Hong Kong, Taiwan, Singapore, Brunei, Japan, South Korea, Australia, New Zealand", "UEB / Mandarin / Japanese / Korean", "Inclusive school retail ($30+) cross-subsidizes Impact Fund"],
    ], [1.40, 4.15, 2.75, 3.87], font_sz=11)
    _tb(a3, 0.58, 5.10, 12.17, 0.85, "Full cited workbook (BrailleBridge_22_Country_AsiaPacific_Expansion.xlsx) with 233 live formulas ready to open on laptop.", "Poppins", 12.5, False, RGB_NAVY)

    # A4
    a4 = prs.slides.add_slide(blank)
    _hdr_ftr(a4, BACKUP_NOTES[4], "Q&A Backup A4 · Financial Model", "3-Year Buy-to-Give P&L & Package Pricing", "A4",
             "Source: BrailleBridge Business Model (2026) — planning assumptions at $28.50 avg ASP & $15 landed cost.", "Backup A4")
    _hair_table(a4, 0.58, 1.70, 6.85, [
        ["Year", "Paid", "Revenue", "Surplus", "Impact (70%)", "Free"],
        ["Year 1", "500", "$14,250", "$6,750", "$4,725", "236"],
        ["Year 2", "2,000", "$57,000", "$27,000", "$18,900", "945"],
        ["Year 3", "5,000", "$142,500", "$67,500", "$47,250", "2,362"],
        ["Total", "7,500", "$213,750", "$101,250", "$70,875", "3,543"],
    ], [1.05, 0.95, 1.25, 1.20, 1.40, 1.00], font_sz=11)
    _hair_table(a4, 7.75, 1.70, 5.00, [
        ["Package", "Units", "Price", "Free"],
        ["Single Device", "1", "$30", "0.5"],
        ["Starter Pack", "5", "$150", "2.6"],
        ["Classroom (5%)", "10", "$285", "4.7"],
        ["School (10%)", "25", "$675", "10.5"],
        ["Sponsor Class", "10", "$200", "10.0"],
    ], [2.10, 0.85, 1.05, 1.00], font_sz=11)

    # A5
    a5 = prs.slides.add_slide(blank)
    _hdr_ftr(a5, BACKUP_NOTES[5], "Q&A Backup A5 · Classroom Telemetry", "Multi-ESP32 BLE NUS, USB Serial & Exam Privacy", "A5",
             "Source: braille-desktop/relay.py, main.py, protocol.py & BrailleBridge_v12.exe.", "Backup A5")
    _hair_table(a5, 0.58, 1.66, 12.17, [
        ["Layer", "Implementation", "Classroom / Exam Benefit"],
        ["Multi-ESP32 Pool", "RelayManager + BleManager (bleak + asyncio)", "BrailleBridge 2 & 3 stream into isolated Student Document Tabs"],
        ["Radio Activation", "winrt.windows.devices.radios auto-enable + _op_lock", "Prevents Windows BLE off-state failures & scan collisions"],
        ["USB Serial Option", "CP210x / CH9102 / CH340 at 115200 (dtr/rts=False)", "Wired alternative if venue 2.4 GHz RF band is heavily congested"],
        ["Stream Sanitizer", "Boot-byte filter + inline SYSTEM:BKSP / CAP splitter", "Zero ROM boot garbage or raw control strings in student prose"],
        ["Exam Privacy", "Local-only storage + silent linear Outemu Red switches", "Zero cloud upload; silent typing preserves exam dignity & integrity"],
    ], [2.40, 4.75, 5.02], font_sz=11.5)

    # A6
    a6 = prs.slides.add_slide(blank)
    _hdr_ftr(a6, BACKUP_NOTES[6], "Q&A Backup A6 · BB2 R&D Deep Dive", "Passive Friction Pins & Scaling Challenges", "A6",
             "Sources: BrailleBridge2_Research_Case_Study.docx & braille_bridge_2_mini_v0.html (Folder 2 Figures).", "Backup A6", dark=True)
    for idx, (rel, cap) in enumerate([
        ("bb2/bb2_miniv0_exploded.png", "Mini V0 Exploded CAD (3.6×)"),
        ("bb2/bb2_pin_cross_section.png", "Friction-Held Pin Cross-Section"),
        ("bb2/bb2_tablet_cutaway.png", "40×25 Cutaway Concept (Unbuilt)"),
    ]):
        px = 0.58 + idx * 4.14
        _rect(a6, px, 1.54, 3.88, 3.30, fill_rgb=RGB_NAVY_CARD, line_rgb=RGB_SOFT_WHITE, line_pt=0.75)
        _pic_fit(a6, rel, px + 0.14, 1.68, 3.60, 2.68, alt=cap)
        _tb(a6, px + 0.10, 4.46, 3.68, 0.28, cap, "Poppins", 10, False, RGB_SOFT_WHITE, PP_ALIGN.CENTER, name="diagram_label")
    _hair_table(a6, 0.58, 5.10, 12.17, [
        ["Mini V0 Specs", "6×1 cells (36 pins) · 5 actuators (3×SG90 + 28BYJ-48 + MG90S) · 9 mm pitch · 293×113×53 mm · ~$17–$25 parts"],
        ["Open R&D Items", "1) 1× UKAAF 2.5 mm pitch miniaturization · 2) Bench endurance & finger force · 3) Bangla encoding · 4) Blind-reader trials"],
    ], [2.25, 9.92], font_sz=10.5, dark=True, header=False)

    # A7
    a7 = prs.slides.add_slide(blank)
    _hdr_ftr(a7, BACKUP_NOTES[7], "Q&A Backup A7 · Validation & Bangla Roadmap", "Institutional Evidence & Dictionary Audit", "A7",
             "BERDO (youtu.be/4cl6KOXK6Is); Dhaka University Resource Centre (youtu.be/cBVkKMnPTk8); braile/braile.ino.", "Backup A7")
    _pic_fit(a7, "logos/partners/berdo-new-logo-Z-1.png", 0.85, 1.54, 2.40, 0.72, alt="BERDO Logo")
    _pic_fit(a7, "logos/partners/ekushey", 4.10, 1.50, 1.15, 0.80, alt="Ekushey Padak Emblem")
    _pic_fit(a7, "logos/partners/du-logo.png", 6.45, 1.50, 1.15, 0.80, alt="Dhaka University Logo")
    _pic_fit(a7, "logos/partners/sightsavers-logo.png", 9.00, 1.54, 3.00, 0.72, alt="Sightsavers Logo")
    _rule(a7, 0.58, 2.42, 12.17, RGB_NAVY, 1.4)
    _hair_table(a7, 0.58, 2.66, 12.17, [
        ["Area", "Current Status", "Next Verified Milestone"],
        ["BERDO (Mirpur)", "Demonstrated with founder Md. Saidul Huq & staff", "Supervised classroom pilot measuring speed, accuracy & repair cost"],
        ["DU & Sightsavers", "Benchmarked with blind students vs. Perkins Brailler", "Formal consent-based exam writing study with DU Resource Centre"],
        ["Bharati Bangla", "52-entry firmware table + 10 Shift vowel matras live", "Full character-by-character audit with certified Bangla Braille teachers"],
        ["NCTB STEM Symbols", "Core arithmetic (+ − × ÷ =) & digits live", "Align extended math/science symbols with 2024 NCTB curriculum"],
    ], [2.20, 4.90, 5.07], font_sz=11)
    _rect(a7, 0.58, 5.66, 0.90, 0.90, fill_rgb=RGB_WHITE, line_rgb=RGB_NAVY, line_pt=1.2)
    _pic_fit(a7, "decor/qr_berdo_video.png", 0.62, 5.70, 0.82, 0.82, alt="Scan QR for BERDO Video")
    _tb(a7, 1.62, 5.72, 4.88, 0.24, "SCAN QR OR CLICK TO WATCH", "Poppins", 9, True, RGB_SLATE, name="diagram_label")
    _rect(a7, 1.62, 6.00, 4.88, 0.46, fill_rgb=RGB_ORANGE_HI)
    _tb(a7, 1.66, 6.08, 4.80, 0.30, "▶ BERDO Field Test · youtu.be/4cl6KOXK6Is", "Poppins", 10.5, True, RGB_WHITE, PP_ALIGN.CENTER, name="diagram_label", url="https://youtu.be/4cl6KOXK6Is")
    _rect(a7, 6.82, 5.66, 0.90, 0.90, fill_rgb=RGB_WHITE, line_rgb=RGB_NAVY, line_pt=1.2)
    _pic_fit(a7, "decor/qr_du_video.png", 6.86, 5.70, 0.82, 0.82, alt="Scan QR for DU Video")
    _tb(a7, 7.86, 5.72, 4.88, 0.24, "SCAN QR OR CLICK TO WATCH", "Poppins", 9, True, RGB_SLATE, name="diagram_label")
    _rect(a7, 7.86, 6.00, 4.88, 0.46, fill_rgb=RGB_ORANGE_HI)
    _tb(a7, 7.90, 6.08, 4.80, 0.30, "▶ DU & Sightsavers · youtu.be/cBVkKMnPTk8", "Poppins", 10.5, True, RGB_WHITE, PP_ALIGN.CENTER, name="diagram_label", url="https://youtu.be/cBVkKMnPTk8")

    prs.save(str(out_pptx))


def main() -> None:
    DECK_OUT.mkdir(parents=True, exist_ok=True)
    QA_OUT.mkdir(parents=True, exist_ok=True)

    # 1. Build EXACT 15-Slide Main APICTA Championship Deck
    main_slides = build_main_html_slides()
    assert len(main_slides) == 15, f"Expected 15 main slides, got {len(main_slides)}"
    html_main = DECK_OUT / "BrailleBridge_APICTA_Deck.html"
    pdf_main = DECK_OUT / "BrailleBridge_APICTA_Deck.pdf"
    pptx_main = DECK_OUT / "BrailleBridge_APICTA_Deck.pptx"
    html_main.write_text(render_html_document(main_slides, "BrailleBridge — APICTA 15-Slide Championship Deck"), encoding="utf-8")
    print(f"Wrote Main HTML (15 slides): {html_main} ({html_main.stat().st_size:,} B)")
    export_pdf_via_chrome(html_main, pdf_main)
    print(f"Wrote Main PDF  (15 slides): {pdf_main} ({pdf_main.stat().st_size:,} B)")
    build_main_pptx_deck(pptx_main)
    print(f"Wrote Main PPTX (15 slides): {pptx_main} ({pptx_main.stat().st_size:,} B)")

    # 2. Build 7 Standalone Q&A Backup Slides (A1-A7) in 04_Judge_QA_CheatSheet/
    backup_slides = build_backup_html_slides()
    assert len(backup_slides) == 7
    html_qa = QA_OUT / "BrailleBridge_APICTA_QA_Backup_Slides.html"
    pdf_qa = QA_OUT / "BrailleBridge_APICTA_QA_Backup_Slides.pdf"
    pptx_qa = QA_OUT / "BrailleBridge_APICTA_QA_Backup_Slides.pptx"
    html_qa.write_text(render_html_document(backup_slides, "BrailleBridge — APICTA Q&A Backup Slides (A1–A7)", nav_prefix="A"), encoding="utf-8")
    print(f"Wrote Backup HTML (7 slides): {html_qa} ({html_qa.stat().st_size:,} B)")
    export_pdf_via_chrome(html_qa, pdf_qa)
    print(f"Wrote Backup PDF  (7 slides): {pdf_qa} ({pdf_qa.stat().st_size:,} B)")
    build_backup_pptx_deck(pptx_qa)
    print(f"Wrote Backup PPTX (7 slides): {pptx_qa} ({pptx_qa.stat().st_size:,} B)")


if __name__ == "__main__":
    main()
