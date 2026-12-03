"""Build Deliverable 5: BrailleBridge Technical & Code Judge-Defense Cheat Sheet (.docx & .pdf).

Gives the founder:
  1. Plain-English Decoder for EVERY technical term on every slide (JP1, J5, Pololu S9V11F5,
     1N5819, ERC/DRC/Parity, HASL, BLE HID vs NUS, 15 ms debounce, 0 ms release-commit,
     Hamming-1, UTF-8, dtr/rts=False, 115200 baud, SAPI booster, Outemu Red, UKAAF 2.5 mm, etc.)
     with 10-second explanation + 1-sentence judge answer.
  2. Live "Judge Wants to See the Code!" Jump Map with exact post-cleanup file paths, exact
     line numbers, VS Code jump commands (`code -g file:line`), real code snippets pulled directly
     from the cleaned repo, and plain-English walkthrough bullets for every core subsystem.
"""

from __future__ import annotations

import base64
import html as html_lib
import shutil
import subprocess
from pathlib import Path

import docx
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Inches, Pt, RGBColor

ROOT = Path(r"c:\Projects\braile_bridge")
PKG_DIR = ROOT / "APICTA_Championship_Package"
DL_DIR = Path(r"C:\Users\Samin Yeasar\Downloads\APICTA_Championship_Package")
OUT_WS = PKG_DIR / "05_Technical_Defense_CheatSheet"
OUT_DL = DL_DIR / "05_Technical_Defense_CheatSheet"
FONTS_DIR = PKG_DIR / "_build" / "fonts"
ASSETS_DIR = PKG_DIR / "_build" / "assets_transparent"
CHROME_EXE = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")

NAVY_HEX = "001242"
ORANGE_HEX = "FF7315"
ROW_ALT_HEX = "F4EFE7"
RGB_NAVY = RGBColor(0x00, 0x12, 0x42)
RGB_ORANGE = RGBColor(0xFF, 0x73, 0x15)
RGB_SLATE = RGBColor(0x4A, 0x55, 0x68)
RGB_WHITE = RGBColor(0xFF, 0xFF, 0xFF)


def read_snippet(rel: str, start_line: int, end_line: int) -> str:
    lines = (ROOT / rel).read_text(encoding="utf-8", errors="ignore").splitlines()
    chunk = lines[max(0, start_line - 1) : min(len(lines), end_line)]
    return "\n".join(f"{start_line + i:4d} | {ln}" for i, ln in enumerate(chunk))


# ---------------------------------------------------------------------------
# SECTION 1: PLAIN-ENGLISH TECHNICAL GLOSSARY (EVERY TERM ON EVERY SLIDE)
# ---------------------------------------------------------------------------
GLOSSARY: list[tuple[str, str, str, str]] = [
    (
        "JP1 (Power Mode Header — Pins 1-2 vs 2-3)",
        "Slide 9 (PCB v4)",
        "A tiny 3-pin plastic jumper switch on the PCB that lets a school choose how to power the keyboard.",
        "Pins 1-2 run 4 standard AA batteries directly (max 6.5V) for cheap rural setups; pins 2-3 route power through our J5 voltage regulator so any 3-16V battery pack or adapter works safely.",
    ),
    (
        "J5 / Pololu S9V11F5 (3-16V Buck-Boost)",
        "Slide 9 (PCB v4)",
        "A small drop-in voltage converter chip that takes any battery voltage from 3V up to 16V and outputs a steady, clean 5V (up to 1.5A) for the ESP32.",
        "Buck means stepping voltage down (e.g., 12V to 5V) and boost means stepping it up (e.g., dying AA batteries at 3.2V back up to 5V), so the keyboard never browns out.",
    ),
    (
        "Dual 1N5819 Schottky Diodes (D1 & D2)",
        "Slide 9 (PCB v4)",
        "Two one-way electrical valves that let current flow forward while blocking accidental reverse current.",
        "D2 protects the board if a student inserts AA batteries backwards, and D1 prevents battery power from back-feeding into the teacher's laptop USB port.",
    ),
    (
        "J2.19 = VIN (ESP32 Power Pin)",
        "Slide 9 / Backup A1",
        "Pin 19 on header J2 is the 5V input pin (VIN) of the 38-pin ESP32 DevKit, which feeds the ESP32's onboard 3.3V regulator.",
        "Routing our protected 5V rail straight into J2.19 ensures the ESP32 runs reliably from either USB or batteries without frying the 3.3V logic pins.",
    ),
    (
        "0 ERC / 0 DRC / 0 Parity Errors (KiCad 10)",
        "Slide 9 (PCB v4)",
        "Automated engineering checks in KiCad: ERC checks the circuit schematic logic, DRC checks physical copper trace spacing/widths, and Parity confirms every schematic pin matches the PCB.",
        "Zero errors with zero rules ignored means our JLCPCB manufacturing files are verified and ready for factory fabrication.",
    ),
    (
        "2-Layer FR-4 · HASL Lead-Free · 31 Vias (27 GND)",
        "Slide 9 (PCB v4)",
        "Standard fiberglass PCB (FR-4) with copper on top and bottom, lead-free solder coating (HASL), and 31 tiny copper holes (vias) connecting both sides—27 stitched to Ground.",
        "Heavy ground-plane stitching reduces electrical noise around the ESP32's 2.4 GHz Bluetooth antenna and keeps manufacturing cost under $1 per board.",
    ),
    (
        "15 ms Debounce & 0 ms Release-Commit (100+ WPM)",
        "Slide 8 (Firmware)",
        "Mechanical switches physically bounce for a few milliseconds when pressed; 15 ms debounce ignores that noise. 0 ms release-commit means the letter fires the exact millisecond your fingers lift.",
        "Our earlier prototype waited 180 ms (capping speed at ~52 WPM). Firing on release removes that artificial wait so fast Perkins writers can exceed 100 WPM without split chords.",
    ),
    (
        "6-Bit Chord Bitmask (63 Chords × 4 Layers = 252)",
        "Slide 8 (Firmware)",
        "Each of the 6 Braille dots is 1 binary bit (bit 0 to bit 5). Pressing dots together builds a number from 1 to 63 (2^6 - 1).",
        "Looking up that number across 4 layers (English, Bangla, Shift Math/Digits, Shift Bangla Matras) gives 252 outputs inside one tiny lookup array.",
    ),
    (
        "Hamming-1 Pairs (51 English Pairs)",
        "Backup A2",
        "Two Braille letters that differ by only 1 single dot (for example, 'a' = dot 1 and 'b' = dots 1+2).",
        "Because 51 English letter pairs are only 1 dot apart, a timer-based engine easily misreads slow fingers; our release-commit engine eliminates finger-skew splits.",
    ),
    (
        "BLE HID (0x1812) vs. BLE NUS (6E400001)",
        "Slides 5, 8 (Firmware)",
        "HID makes the ESP32 act like a standard Bluetooth keyboard on any phone/PC. NUS (Nordic UART Service) is a custom wireless text pipe.",
        "Standard BLE HID cannot send raw Bengali UTF-8 or separate multiple students—so we run BOTH: HID for plug-and-play English typing, and NUS for Bangla + multi-student teacher tabs.",
    ),
    (
        "USB Serial 115200 Baud & dtr=False, rts=False",
        "Slide 5 (Live Demo)",
        "115200 baud is the wired data speed over USB. DTR/RTS are two USB control signals that normally auto-reset an ESP32 when a computer opens the port.",
        "Setting dtr=False and rts=False in relay.py lets the teacher app plug into a student's keyboard mid-exam without rebooting the ESP32 or dropping their sentence.",
    ),
    (
        "Boot-Byte Sanitizer & UTF-8 Incremental Decoder",
        "Slide 5 / Backup A5",
        "When an ESP32 boots, its ROM spits out raw debug text; and Bangla characters take 3 bytes in UTF-8, which can split across two Bluetooth packets.",
        "Our sanitizer strips ROM boot noise before it reaches the teacher screen, and our incremental UTF-8 decoder reassembles split 3-byte Bangla characters cleanly.",
    ),
    (
        "Outemu Red Linear Switches (45g · 50M Presses)",
        "Slide 7 (Hardware)",
        "Off-the-shelf silent mechanical keyboard switches with no loud clicky bump, needing 45 grams of finger force.",
        "Blind students told us loud mechanical Perkins Braillers disrupt exam halls; Outemu Red switches are silent, light to press, cost ~$0.37 each, and swap locally.",
    ),
    (
        "SAPI Voice Booster (100–300% Software Gain)",
        "Slide 10 (Software)",
        "Windows' built-in offline Text-to-Speech (SAPI) running inside a persistent background worker with software volume amplification.",
        "Regular laptop speakers are too quiet in a 30-student classroom, so our offline audio booster lets blind students hear spoken letters and words clearly without internet.",
    ),
    (
        "Passive Friction-Held Pins & 0 mW Hold (BB2)",
        "Slide 14 (BB2 R&D)",
        "Instead of putting 6,000 tiny electric motors under 6,000 dots, each plastic pin sits snugly in a friction channel—once pushed up by a shared moving writer, it stays up with zero electricity.",
        "Cost scales with the small moving writer (5 actuators on our working 3.6x Mini V0 bench prototype), not the number of dots—and pages stay readable during power cuts.",
    ),
    (
        "UKAAF 2.5 mm Pitch (BB2 1× Miniaturization)",
        "Slide 14 / Backup A6",
        "The official international Braille dot spacing standard (2.5 mm center-to-center between dots in a cell).",
        "Our bench-working Mini V0 uses 9 mm pitch (3.6x scale) to prove the passive-pin physics with $17-$25 hobby servos; shrinking to 2.5 mm 1x pitch is our honest next R&D step.",
    ),
    (
        "Apache 2.0 Open-Core vs. DPDT Trademark",
        "Slide 13 (IP)",
        "Apache 2.0 lets schools and local makers legally inspect, build, and repair our hardware/firmware; DPDT is Bangladesh's Department of Patents, Designs & Trademarks.",
        "Open-core eliminates vendor lock-in for rural NGOs, while our planned DPDT trademark, audited Impact Fund, and school training build long-term institutional trust.",
    ),
]


# ---------------------------------------------------------------------------
# SECTION 2: LIVE "JUDGE WANTS TO SEE THE CODE!" JUMP MAP + REAL SNIPPETS
# ---------------------------------------------------------------------------
CODE_PLAYS: list[dict[str, object]] = [
    {
        "title": "1. Multi-Bluetooth (Multi-ESP32) Concurrent Connections & Isolated Student Tabs",
        "when": "Judge asks: 'How does one laptop connect to multiple BrailleBridge ESP32s over Bluetooth at the same time without mixing up student text?'",
        "file": "braille-desktop/relay.py",
        "jump": "code -g braille-desktop/relay.py:270",
        "lines": "L270–L295 (BleManager asyncio loop) & L429–L475 (per-device BLE connect + isolated notify callback)",
        "bullets": [
            "BleManager spawns one dedicated background asyncio event loop (L287) using Bleak so multiple BLE devices stay connected simultaneously without freezing the desktop UI.",
            "Every connected ESP32 gets its own BleakClient and its own closure `on_notify(sender, data)` (L455) bound to that specific student's `port_name` (`BLE:<MAC>`) and UTF-8 buffer.",
            "When bytes arrive on NUS TX UUID `6E400003-...`, `on_notify` decodes UTF-8 incrementally and routes each completed line into `RelayManager._forward_line(port_name, conn, line)` (L936), which updates ONLY that student's document tab.",
        ],
        "snippet": read_snippet("braille-desktop/relay.py", 429, 475),
    },
    {
        "title": "2. Windows Bluetooth Discovery (Active Scan + Already-Paired WinRT Devices)",
        "when": "Judge asks: 'What happens if a student's ESP32 is already paired to Windows—why doesn't your BLE scanner miss it?'",
        "file": "braille-desktop/relay.py",
        "jump": "code -g braille-desktop/relay.py:353",
        "lines": "L353–L405 (`scan_devices` merging Bleak advertisements + WinRT paired/connected devices)",
        "bullets": [
            "Windows hides already-connected BLE devices from standard advertisement scans.",
            "`scan_devices()` runs a `BleakScanner.discover()` sweep AND queries `winrt.windows.devices.enumeration` (`_discover_winrt_paired_or_connected`, L300) to catch every paired/connected BrailleBridge.",
            "An async lock (`self._op_lock`) prevents back-to-back scan/connect collisions on Windows BLE stacks.",
        ],
        "snippet": read_snippet("braille-desktop/relay.py", 353, 392),
    },
    {
        "title": "3. USB Serial 115200-Baud Wired Alternative (Non-Reset dtr=False, rts=False)",
        "when": "Judge asks: 'What if the exam hall has terrible 2.4 GHz Bluetooth interference? And won't plugging in USB reboot the ESP32?'",
        "file": "braille-desktop/relay.py",
        "jump": "code -g braille-desktop/relay.py:614",
        "lines": "L646–L676 (`RelayManager.open_port` opening COMx at 115200 with dtr=False, rts=False)",
        "bullets": [
            "RelayManager uses the exact same Student Tab interface for both `BLE:...` and `COMx` USB serial ports—so switching a student to USB takes 2 seconds.",
            "We explicitly set `ser.dtr = False` and `ser.rts = False` before opening the serial port so Windows does NOT pulse the ESP32 EN/BOOT reset circuit.",
            "A per-port reader thread (`_read_loop`, L896) streams USB bytes through the exact same `_forward_line` pipeline.",
        ],
        "snippet": read_snippet("braille-desktop/relay.py", 648, 680),
    },
    {
        "title": "4. 0 ms Release-Commit Chording Engine & 15 ms Per-Key Debounce (100+ WPM)",
        "when": "Judge asks: 'Show me how your ESP32 firmware actually reads 6-dot chords at 100+ WPM without a 180 ms timer delay.'",
        "file": "braile/braile.ino",
        "jump": "code -g braile/braile.ino:320",
        "lines": "L193–L218 (`PinFilter` 15 ms debounce) & L335–L375 (6-bit chord bitmask + instant release commit)",
        "bullets": [
            "Every key runs its own `PinFilter` (L193) requiring `debounceMs` (default 15 ms) of stable contact before changing state—filtering mechanical bounce without slowing typing.",
            "While any dot is held, `chordMask |= (1 << i)` accumulates all pressed dots into a 6-bit integer (1–63).",
            "The instant all dots lift (`allReleased = !anyDot`, L351), `processChord(chordMask)` fires immediately with `DEFAULT_WINDOW_MS = 0`—zero artificial wait!",
        ],
        "snippet": read_snippet("braile/braile.ino", 335, 374),
    },
    {
        "title": "5. Single-Array Bilingual Dictionary (English + Bharati Bangla — Scalable to 22 APAC Languages)",
        "when": "Judge asks: 'You claim adapting to Hindi, Indonesian, or Vietnamese needs zero hardware changes—show me the table.'",
        "file": "braile/braile.ino",
        "jump": "code -g braile/braile.ino:15",
        "lines": "L15–L45 (`struct BrailleEntry` & `brailleTable[]`)",
        "bullets": [
            "Every 6-dot chord maps directly to both an English ASCII string and a Bangla UTF-8 string inside one `struct BrailleEntry` table.",
            "Holding Dots 4+5+6 flips `isBangla`, and `sendChar()` (L405) automatically routes ASCII over BLE HID and UTF-8 over BLE NUS + USB Serial.",
            "To ship Hindi, Malay, Urdu, or Thai, we only swap the UTF-8 string column in this single array—zero PCB or logic redesign.",
        ],
        "snippet": read_snippet("braile/braile.ino", 15, 42),
    },
    {
        "title": "6. Dual BLE Profile: Standard HID Keyboard + Nordic UART Service (NUS) on One ESP32",
        "when": "Judge asks: 'How can one ESP32 work as a standard keyboard AND stream Bangla/multi-student telemetry to your teacher app?'",
        "file": "braile/BBKeyboard.cpp",
        "jump": "code -g braile/BBKeyboard.cpp:98",
        "lines": "L122–L148 (`BBKeyboard::begin` registering NUS alongside HID) & L552–L574 (`streamText`)",
        "bullets": [
            "`BBKeyboard::begin()` initializes the standard BLE HID service (`0x1812`) AND attaches the Nordic UART Service (`6E400001-B5A3-F393-E0A9-E50E24DCCA9E`) on the same BLE GATT server.",
            "`streamText()` chunks UTF-8 strings safely into 20-byte BLE notifications on the NUS TX characteristic so Bengali characters never truncate.",
        ],
        "snippet": read_snippet("braile/BBKeyboard.cpp", 122, 148),
    },
    {
        "title": "7. Multi-ESP32 Demo Firmware (`BrailleBridge 2` & `BrailleBridge 3`) + Android Multi-BLE",
        "when": "Judge asks: 'How are your stage demo ESP32s named, and does your Android app also support multiple BLE devices?'",
        "file": "braile_bridge_2/braile_bridge_2.ino & braillebridge/.../ble/BleProxyService.kt",
        "jump": "code -g braillebridge/app/src/main/java/com/example/ble/BleProxyService.kt:472",
        "lines": "braile_bridge_2.ino L7–L15 & BleProxyService.kt L472–L500",
        "bullets": [
            "Each classroom unit advertises a distinct BLE device name (`BrailleBridge 2`, `BrailleBridge 3`, etc.) with the exact same NUS UUID so the teacher app auto-discovers and separates every student.",
            "On Android, `BleProxyService` runs as a foreground service managing a map of concurrent `BleDeviceConn` GATT connections (`connect()` at L472).",
        ],
        "snippet": read_snippet("braile_bridge_2/braile_bridge_2.ino", 1, 20),
    },
]


def _shade_cell(cell, fill_hex: str) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>'))


def _set_cell_margins(cell, top=80, bottom=80, left=110, right=110) -> None:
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
    tblPr.append(
        parse_xml(
            f'<w:tblBorders {nsdecls("w")}>'
            f'<w:top w:val="single" w:sz="12" w:space="0" w:color="{NAVY_HEX}"/>'
            f'<w:bottom w:val="single" w:sz="12" w:space="0" w:color="{NAVY_HEX}"/>'
            f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
            f'<w:left w:val="none"/><w:right w:val="none"/><w:insideV w:val="none"/>'
            f"</w:tblBorders>"
        )
    )


def _font_css() -> str:
    entries = [
        ("Noto Serif Ethiopic", "NotoSerifEthiopic-Bold.ttf", "100 900"),
        ("Noto Serif", "NotoSerif-Bold.ttf", 700),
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


def build_docx(docx_path: Path) -> None:
    doc = docx.Document()
    for sec in doc.sections:
        sec.top_margin = Inches(0.55)
        sec.bottom_margin = Inches(0.55)
        sec.left_margin = Inches(0.60)
        sec.right_margin = Inches(0.60)

    h0 = doc.add_heading("BrailleBridge — Technical & Code Judge-Defense Cheat Sheet", level=0)
    for r in h0.runs:
        r.font.name = "Noto Serif Ethiopic"
        r.font.color.rgb = RGB_NAVY

    p_intro = doc.add_paragraph()
    r = p_intro.add_run(
        "Quick-reference guide for APICTA technical Q&A: (1) Plain-English decoder for every hardware, PCB, firmware, "
        "BLE, and business term on your slides; (2) Exact VS Code file & line-number jump map with live code snippets "
        "from your cleaned repository so you can show any judge the exact code in 2 seconds."
    )
    r.font.name = "Poppins"
    r.font.size = Pt(9.5)
    r.font.color.rgb = RGB_SLATE

    # Part 1: Plain-English Glossary Table
    h1 = doc.add_heading("Part 1: Every Technical Term Explained in Plain English", level=1)
    for r in h1.runs:
        r.font.name = "Noto Serif Ethiopic"
        r.font.color.rgb = RGB_NAVY

    tbl = doc.add_table(rows=1, cols=4)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    _set_table_hairlines(tbl)
    hdrs = ["Technical Term", "Slide", "10-Second Plain English", "1-Sentence Judge Answer"]
    widths = [Inches(1.65), Inches(0.85), Inches(2.25), Inches(2.55)]
    for ci, text in enumerate(hdrs):
        cell = tbl.rows[0].cells[ci]
        cell.width = widths[ci]
        _shade_cell(cell, NAVY_HEX)
        _set_cell_margins(cell, 90, 90, 90, 90)
        run = cell.paragraphs[0].add_run(text)
        run.font.name = "Poppins"
        run.font.size = Pt(8.5)
        run.font.bold = True
        run.font.color.rgb = RGB_WHITE

    for idx, (term, slide_ref, plain, answer) in enumerate(GLOSSARY):
        row = tbl.add_row()
        bg = ROW_ALT_HEX if idx % 2 == 1 else "FFFFFF"
        for ci, val in enumerate((term, slide_ref, plain, answer)):
            cell = row.cells[ci]
            cell.width = widths[ci]
            _shade_cell(cell, bg)
            _set_cell_margins(cell, 65, 65, 85, 85)
            run = cell.paragraphs[0].add_run(val)
            run.font.name = "Poppins"
            run.font.size = Pt(8.2)
            if ci == 0:
                run.font.bold = True
                run.font.color.rgb = RGB_NAVY
            elif ci == 1:
                run.font.bold = True
                run.font.color.rgb = RGB_ORANGE
            else:
                run.font.color.rgb = RGB_NAVY

    # Part 2: Live Code Jump Map
    doc.add_page_break()
    h2 = doc.add_heading("Part 2: 'Show Me the Code!' — Live Jump Map & Exact Snippets", level=1)
    for r in h2.runs:
        r.font.name = "Noto Serif Ethiopic"
        r.font.color.rgb = RGB_NAVY

    for play in CODE_PLAYS:
        hp = doc.add_heading(str(play["title"]), level=2)
        for r in hp.runs:
            r.font.name = "Noto Serif Ethiopic"
            r.font.size = Pt(11.5)
            r.font.color.rgb = RGB_NAVY

        pm = doc.add_paragraph()
        pm.paragraph_format.space_after = Pt(3)
        r1 = pm.add_run("Judge Trigger: ")
        r1.bold = True
        r1.font.name = "Poppins"
        r1.font.size = Pt(8.5)
        r1.font.color.rgb = RGB_ORANGE
        r2 = pm.add_run(str(play["when"]) + "\n")
        r2.font.name = "Poppins"
        r2.font.size = Pt(8.5)
        r3 = pm.add_run(f"Open in VS Code: {play['jump']}   |   Location: {play['file']} ({play['lines']})")
        r3.bold = True
        r3.font.name = "Consolas"
        r3.font.size = Pt(8.2)
        r3.font.color.rgb = RGB_NAVY

        for b in play["bullets"]:
            pb = doc.add_paragraph(style="List Bullet")
            pb.paragraph_format.space_after = Pt(2)
            rb = pb.add_run(str(b))
            rb.font.name = "Poppins"
            rb.font.size = Pt(8.4)
            rb.font.color.rgb = RGB_NAVY

        # Code box table (single shaded cell)
        ct = doc.add_table(rows=1, cols=1)
        ct.alignment = WD_TABLE_ALIGNMENT.CENTER
        cc = ct.rows[0].cells[0]
        cc.width = Inches(7.3)
        _shade_cell(cc, "0B1326")
        _set_cell_margins(cc, 90, 90, 120, 120)
        cp = cc.paragraphs[0]
        cp.paragraph_format.line_spacing = 1.05
        cr = cp.add_run(str(play["snippet"]))
        cr.font.name = "Consolas"
        cr.font.size = Pt(7.2)
        cr.font.color.rgb = RGBColor(0xE2, 0xE8, 0xF5)

        sp = doc.add_paragraph()
        sp.paragraph_format.space_after = Pt(4)

    doc.save(str(docx_path))
    print(f"Wrote Tech CheatSheet DOCX: {docx_path} ({docx_path.stat().st_size:,} B)")


def build_pdf(pdf_path: Path) -> None:
    logo_b64 = base64.b64encode((ASSETS_DIR / "logos" / "logo-braille.png").read_bytes()).decode("ascii")
    gloss_rows = "".join(
        f"<tr><td><strong>{html_lib.escape(t)}</strong></td>"
        f"<td class='sl'>{html_lib.escape(s)}</td>"
        f"<td>{html_lib.escape(pl)}</td>"
        f"<td>{html_lib.escape(ans)}</td></tr>"
        for t, s, pl, ans in GLOSSARY
    )
    code_blocks = []
    for play in CODE_PLAYS:
        blist = "".join(f"<li>{html_lib.escape(str(b))}</li>" for b in play["bullets"])
        code_blocks.append(
            f"<div class='code-card'>"
            f"<h3>{html_lib.escape(str(play['title']))}</h3>"
            f"<div class='trig'><strong>Judge Trigger:</strong> {html_lib.escape(str(play['when']))}</div>"
            f"<div class='jump'><span>VS CODE:</span> <code>{html_lib.escape(str(play['jump']))}</code> &nbsp;&middot;&nbsp; {html_lib.escape(str(play['file']))} ({html_lib.escape(str(play['lines']))})</div>"
            f"<ul>{blist}</ul>"
            f"<pre>{html_lib.escape(str(play['snippet']))}</pre>"
            f"</div>"
        )

    html_str = f"""<!DOCTYPE html>
<html><head><meta charset="UTF-8"><style>
{_font_css()}
@page {{ size: A4; margin: 13mm 12mm; }}
body {{ font-family: 'Poppins', sans-serif; color: #001242; font-size: 9pt; line-height: 1.4; margin: 0; }}
.hdr {{ display: flex; justify-content: space-between; align-items: center; border-bottom: 2.5px solid #001242; padding-bottom: 8px; margin-bottom: 12px; }}
.hdr h1 {{ font: 700 18pt 'Noto Serif Ethiopic', 'Noto Serif', serif; margin: 0; color: #001242; }}
.hdr .sub {{ font-size: 8.5pt; color: #4A5568; margin-top: 3px; }}
.hdr img {{ height: 34px; }}
h2 {{ font: 700 13pt 'Noto Serif Ethiopic', 'Noto Serif', serif; color: #001242; border-bottom: 2px solid #FF7315; display: inline-block; padding-bottom: 2px; margin: 14px 0 8px 0; }}
table {{ width: 100%; border-collapse: collapse; font-size: 7.8pt; }}
th {{ background: #001242; color: #fff; text-align: left; padding: 6px 7px; font-weight: 600; }}
td {{ padding: 5.5px 7px; border-bottom: 1px solid #D8DCE6; vertical-align: top; }}
tr:nth-child(even) td {{ background: #F7F3EC; }}
.sl {{ color: #FF7315; font-weight: 700; white-space: nowrap; }}
.pb {{ page-break-before: always; }}
.code-card {{ border: 1px solid #CBD2E0; border-left: 4px solid #FF7315; padding: 9px 11px; margin-bottom: 11px; page-break-inside: avoid; background: #FAF8F4; }}
.code-card h3 {{ font: 700 10.5pt 'Noto Serif Ethiopic', 'Noto Serif', serif; margin: 0 0 4px 0; color: #001242; }}
.trig {{ font-size: 8pt; color: #1E293B; margin-bottom: 4px; }}
.trig strong {{ color: #FF7315; }}
.jump {{ font-size: 7.8pt; background: #001242; color: #E2E8F5; padding: 4px 8px; margin-bottom: 5px; font-family: Consolas, monospace; }}
.jump span {{ color: #FF7315; font-weight: 700; }}
ul {{ margin: 4px 0 6px 16px; padding: 0; font-size: 8pt; }}
li {{ margin-bottom: 2px; }}
pre {{ background: #0B1326; color: #E2E8F5; padding: 7px 9px; margin: 0; font: 6.7pt/1.28 Consolas, monospace; white-space: pre-wrap; word-break: break-all; border-radius: 2px; }}
</style></head><body>
<div class="hdr">
  <div>
    <h1>BrailleBridge — Technical &amp; Code Judge-Defense Cheat Sheet</h1>
    <div class="sub">Plain-English Hardware / PCB / Firmware / BLE Decoder + Exact VS Code Line-Number Jump Map</div>
  </div>
  <img src="data:image/png;base64,{logo_b64}"/>
</div>

<h2>Part 1: Every Technical Term on Your Slides — Plain English</h2>
<table>
  <thead><tr><th style="width:22%">Technical Term</th><th style="width:11%">Slide</th><th style="width:31%">10-Second Plain English</th><th style="width:36%">1-Sentence Judge Answer</th></tr></thead>
  <tbody>{gloss_rows}</tbody>
</table>

<div class="pb"></div>
<h2>Part 2: &ldquo;Show Me the Code!&rdquo; — Live Jump Map &amp; Exact Snippets</h2>
{"".join(code_blocks)}
</body></html>"""

    tmp_html = PKG_DIR / "_build" / "tmp_tech_cheatsheet.html"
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
    print(f"Wrote Tech CheatSheet PDF:  {pdf_path} ({pdf_path.stat().st_size:,} B)")


def main() -> None:
    OUT_WS.mkdir(parents=True, exist_ok=True)
    OUT_DL.mkdir(parents=True, exist_ok=True)
    docx_ws = OUT_WS / "BrailleBridge_Technical_and_Code_CheatSheet.docx"
    pdf_ws = OUT_WS / "BrailleBridge_Technical_and_Code_CheatSheet.pdf"
    build_docx(docx_ws)
    build_pdf(pdf_ws)
    shutil.copy2(docx_ws, OUT_DL / docx_ws.name)
    shutil.copy2(pdf_ws, OUT_DL / pdf_ws.name)
    print(f"Mirrored both files cleanly to: {OUT_DL}")


if __name__ == "__main__":
    main()
