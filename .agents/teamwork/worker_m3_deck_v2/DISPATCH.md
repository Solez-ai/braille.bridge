# Task Assignment — Worker M3 v2: Plain Hand-Editable Deck (`worker_m3_deck_v2`)

- **Working Directory**: `c:\Projects\braile_bridge\.agents\teamwork\worker_m3_deck_v2`
- **Authoritative Request (READ IN FULL FIRST)**: `c:\Projects\braile_bridge\.agents\teamwork\ORIGINAL_REQUEST.md` (especially `2026-11-30T12:59:26Z` Follow-up!)
- **Project Scope & Contracts**:
  - `c:\Projects\braile_bridge\PROJECT.md`
  - `c:\Projects\braile_bridge\TEST_INFRA.md`
  - `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\canonical_specs.json`
  - `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\research_22_countries.json`
  - `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\assets_transparent\` (**ONLY source images from `assets_transparent/`!**)

## Objective
Build a **plain, clean, hand-editable** championship APICTA presentation inside `c:\Projects\braile_bridge\APICTA_Championship_Package\01_Presentation_Deck\`:
1. **`BrailleBridge_APICTA_Deck.pptx`** (`python-pptx`, 16:9 `13.333 × 7.5 in`, 15 main slides + 7 hidden Q&A Appendix slides `show="0"` = 22 slides, speaker notes populated on all 15 main slides + Appendix jump cues on A1–A7).
2. **`BrailleBridge_APICTA_Deck.html`** (standalone offline-ready interactive HTML deck with base64-embedded transparent PNGs, keyboard `←/→/Space/F/N` nav, speaker notes drawer, slide jump `1–15` + `A1–A7`, timer badge, zero external network dependencies).
3. **`BrailleBridge_APICTA_Deck.pdf`** (pixel-accurate 16:9 PDF exported via Chrome `--headless=new --disable-gpu --no-sandbox --no-pdf-header-footer --print-to-pdf` with `@page { size: 13.333in 7.5in; margin: 0; }`).

## Design Rules ("PLAIN, CLEAN, HAND-EDITABLE — USER WILL DESIGN BY HAND")
- **NO heavy decorative shapes**: Do NOT draw background card rectangles, rounded boxes, pill badges, glowing borders, or layered decorative shapes! Use ONLY clean slide backgrounds (`#FAF6F0` / `#FFFFFF`, plus optional `#001242` Navy on Slide 1 Hook & Slide 15 Thank You), official BrailleBridge logo (`logo-braille.png` / `logo-mark.png` on light, `logo-braille-on-orange.png` on `#001242`), clean PowerPoint native text boxes in spacious 2-column / clean grids, crisp typography (`#001242` Navy headings, `#FF7315` Orange key figures/eyebrows, `#111111` / `#334155` crisp bullets), native PowerPoint tables where appropriate, and floating **transparent-background RGBA PNG images** from `_build/assets_transparent/`!
- **100% Transparent RGBA Images Only**: EVERY image embedded in `.pptx` and `.html` MUST come from `_build/assets_transparent/` (`PNG`, `RGBA`, `alpha==0 > 1%`).
- **Strict Image Exclusions**:
  - **ZERO IRL BERDO/DU photos** (`MY PICS`, `du-photo-*`, `_build/assets/field/*`). On Slide 10 (Field Validation), embed ONLY the clean transparent institutional logos (`berdo-new-logo-Z-1.png`, `du-logo.png`, `sightsavers-logo.png`, optional `একুশে_পদক.png`) + verified validation bullets.
  - **ZERO BB2 motor/servo photos** (`crop_motor*`, `crop_servo*`, `proto_*`). On Slide 13 (BB2 R&D) & Appendix A6, use ONLY the clean transparent Folder 2 visuals (`bb2_tablet_hero.png`, `bb2_miniv0_bridge_top.png`, `bb2_miniv0_exploded.png`, `bb2_miniv0_cutaway_iso.png`, `bb2_pin_cross_section.png`, `bb2_tablet_cutaway.png`, `chart_bb2_actuators.png`).
- **3-Second Readability (`verify_deck.py` strict limits)**:
  - On Slides 1–15: `<= 35` body words per slide (excluding slide title/eyebrow, table cells, chart/diagram labels, and tiny bottom citation footers) and **zero** paragraphs `> 2` sentences!
  - Let's check exact slide outline (15 Main Slides + 7 Appendix Slides A1–A7 = 22 Slides):
    - Slide 1: Visual Hook (`hero-device.png`, `logo-braille-on-orange.png` on `#001242` or `logo-braille.png` on `#FAF6F0`, `$12 parts` vs `$1,895–$5,000`)
    - Slide 2: Who Needs This & Real Problem (WHO `>=2.2B` / `>=1B` / `$411B`, GBD 2020 `43.3M` blind / `11.94M` South Asia, TBS/BBS `92.96%` lack materials / `91.55%` teacher gap / `75.36%` cost / `60%` unenrolled / 7 SSC scribes rejected, NFB `~90%` employed vs `~10%` children)
    - Slide 3: BrailleBridge Solution at a Glance (`device-top-refined.png` + `light_student.png`)
    - Slide 4: Ergonomic Hardware Anatomy (`shot-02-angle-wedge.png` + `shot-09-bottom-bay.png`, `180×80 mm`, `7.1°` tilt, 8 Outemu Red switches, tool-free `4×AA` hatch)
    - Slide 5: Uniqueness vs Commercial Competitors (`chart_cost_comparison.png` + clean native comparison table)
    - Slide 6: Decode-on-Release Chording & Multilingual Firmware (`shot-08-top-switches.png`, `54` `brailleDict` entries, `15 ms` debounce + `0 ms` decode-on-release `100+ WPM`, `Dots 4+5+6` EN↔BN, BLE HID + UTF-8 NUS/Serial)
    - Slide 7: BB1 Wiring Board v4 — Custom Commercial PCB (`view_iso_3d.png` + `view_esp32_3d.png`, `66×52×1.2 mm`, `71` pins / `15` nets / `31` vias / `0` ERC/DRC, `J5`/`JP1`/`D1`/`D2`)
    - Slide 8: Multi-ESP32 Classroom Architecture & Exam Privacy (`light_teacher.png` + `chart_class30_cost.png`, `BrailleBridge 2 & 3` BLE NUS + USB `115200` failover, silent exam privacy, `$900` vs `$56,850`)
    - Slide 9: Desktop, Web & Mobile Software Ecosystem (`light_learn.png` + `light_exports.png`, `SmartFormatter`, `100–300%` SAPI sound booster, Web Serial, Android 128-lang bridge)
    - Slide 10: **Dedicated Field Validation — BERDO & Dhaka University (with Sightsavers)** (**ONLY main slide with partner logos**: `berdo-new-logo-Z-1.png`, `du-logo.png`, `sightsavers-logo.png`, `একুশে_পদক.png`; zero IRL photos)
    - Slide 11: Buy-to-Give Business Model & Unit Economics (`$30` list / `$15` landed / `$15` surplus → `70%` `$10.50` Impact Fund + `30%` `$4.50` Team, `$20` free rural unit = `1` free per `1.9` sold, `$200` Sponsor-a-Classroom 10-pack)
    - Slide 12: 22-Country Asia-Pacific Scale & 3-Year Targets (`chart_buy_to_give_3yr.png`, `210.9M` Blind+MSVI across 22 economies, `500→2,000→5,000` sold / `236→945→2,362` free / `$70,875` Impact Fund, `BrailleEntry` + `JP1/J5`)
    - Slide 13: **BrailleBridge 2 — Future R&D: Passive-Pin Refreshable Display** (`bb2_tablet_hero.png` + `bb2_miniv0_bridge_top.png` + `chart_bb2_actuators.png`; honestly labeled `Early-Stage R&D / Mini V0 Prototype + 3D Concept`, `5` actuators for `36` pins at `3.6×` scale, power-free memory, open `1×` & bench metrics)
    - Slide 14: Roadmap, IP & APICTA Winning Edge (BB1 PCB v4 pilot → regional NGO/ministry rollout → BB2 bench testing; Apache 2.0 + DPDT trademark)
    - Slide 15: Human-Centered Closing & Thank You (2-sentence conviction close + BrailleBridge logo + Q&A prompt)
    - Appendix `A1–A7` (`Slides 16–22`): A1 PCB v4 71-Pin Spec (`view_top_2d.png`, `view_bottom_3d.png`), A2 6-Bit Chording & Hamming Math (`51` pairs), A3 22-Country APAC Summary, A4 3-Year Buy-to-Give Financials, A5 Multi-ESP32 Telemetry & Failover, A6 BB2 Mechanism & Full-Page Tablet (`bb2_miniv0_exploded.png`, `bb2_pin_cross_section.png`, `bb2_tablet_cutaway.png`), A7 Field Validation Backup (BERDO/DU data & Bangla roadmap).
- **Self-Verify**:
  Run `python c:\Projects\braile_bridge\APICTA_Championship_Package\_e2e_tests\verify_deck.py --pkg-dir c:\Projects\braile_bridge\APICTA_Championship_Package --png-dir c:\Projects\braile_bridge\APICTA_Championship_Package\_build\m3_preview_pngs --json` AND visually inspect rendered slide PNGs (`slide_01.png`, `slide_05.png`, `slide_07.png`, `slide_08.png`, `slide_10.png`, `slide_13.png`, `slide_15.png`, `slide_21.png`) via `view_file` to ensure crisp plain readability, zero overlapping text/images, and zero decorative clutter!

Write `progress.md` (`Last visited:` UTC) and `handoff.md` in `c:\Projects\braile_bridge\.agents\teamwork\worker_m3_deck_v2\`, then notify `c7ac0ea3-7af9-4c71-8786-289d601f703f`.
