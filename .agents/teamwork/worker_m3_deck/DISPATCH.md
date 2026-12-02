# Task Assignment — Worker M3 (`worker_m3_deck`)

- **Working Directory**: `c:\Projects\braile_bridge\.agents\teamwork\worker_m3_deck`
- **Authoritative Request (READ IN FULL FIRST)**: `c:\Projects\braile_bridge\.agents\teamwork\ORIGINAL_REQUEST.md`
- **Project Scope & Contracts**:
  - `c:\Projects\braile_bridge\PROJECT.md`
  - `c:\Projects\braile_bridge\TEST_INFRA.md`
  - `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\canonical_specs.json`
  - `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\research_22_countries.json`
  - `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\assets\`

## Objective
Build the championship-grade APICTA presentation deck in **all 3 formats** inside `c:\Projects\braile_bridge\APICTA_Championship_Package\01_Presentation_Deck\`:
1. **`BrailleBridge_APICTA_Deck.pptx`** (`python-pptx`, 16:9 `13.333 × 7.5 in`)
2. **`BrailleBridge_APICTA_Deck.html`** (standalone offline-ready interactive HTML deck with base64-embedded assets, keyboard `←/→/Space/F/N` nav, speaker notes drawer, jump menu `1–15` + Appendix `A1–A7`, timer badge, zero external network/CDN dependencies!)
3. **`BrailleBridge_APICTA_Deck.pdf`** (pixel-accurate 16:9 PDF exported via Chrome `--headless=new --disable-gpu --no-sandbox --print-to-pdf` with `@page { size: 13.333in 7.5in; margin: 0; }`)

## Mandatory Structure (Exact 15 Main Slides + 7 Hidden Q&A Appendix Slides = 22 Slides)
- **Main Slides (`Slides 1–15`)**:
  - **Slide 1**: Visual Hook Opening — zero intro fluff (`hero-device.png`, BrailleBridge `logo-braille.png`, `$12 parts` vs `$1,895–$5,000` contrast hook).
  - **Slide 2**: Who Needs This & Real Problem — strictly cited external stats (WHO `>=2.2B` / `>=1B` / `$411B`, GBD 2020 `43.3M` blind / `11.94M` South Asia, TBS/BBS `92.96%` lack materials / `91.55%` teacher gap / `75.36%` cost / `60%` out of school / 7 SSC scribes rejected, NFB `~90%` employed read Braille vs `~10%` children).
  - **Slide 3**: BrailleBridge Solution in One Visual Glance — BB1 hardware (`device-top-refined.png`) → Desktop Suite (`light_student.png`) → Live Audio/Text/Exam output.
  - **Slide 4**: BB1 Ergonomic Hardware Anatomy — `180×80 mm`, `7.1°` tilt, 8 Outemu Red linear quiet switches, tool-free snap latches & `4×AA` drop hatch (`shot-02-angle-wedge.png`, `shot-09-bottom-bay.png`).
  - **Slide 5**: Core Engineering Uniqueness vs Commercial Competitors — `chart_cost_comparison.png` + concise comparison table (`~$12` parts / `$30` list vs Perkins Classic `$810`, Perkins SMART `$1,895`, Orbit Writer `$149` [phone req.], Mantis Q40 `$1,995`, 40-cell Piezo `$4k–$6k`).
  - **Slide 6**: Decode-on-Release Chording & Bilingual Firmware — `braile.ino` 6-bit bitmask (`252` outputs across 4 layers, 54 `brailleDict` entries: EN + 52 BN + Math), **`15 ms` debounce + `0 ms` decode-on-release (`100+ WPM` peak)**, `Dots 4+5+6` toggle, ASCII BLE HID + UTF-8 BLE NUS/Serial.
  - **Slide 7**: BB1 Wiring Board v4 — Custom Commercial PCB — `view_iso_3d.png` + `view_esp32_3d.png`, `66×52×1.2 mm` KiCad 10, `71` pins / `15` nets / `31` vias / `0` ERC & DRC errors, `J5` Pololu S9V11F5 buck-boost + `JP1` (`1-2 AA <=6.5V`, `2-3 5V module 3-16V`) + `D1/D2`.
  - **Slide 8**: Multi-ESP32 Classroom Architecture & Exam Privacy — `BrailleBridge 2` & `BrailleBridge 3` concurrent BLE NUS + USB Serial `115200` failover into `BrailleBridge_v12.exe` Student Tabs (`light_teacher.png`), `$900` class of 30 vs `$56,850` Perkins SMART (`chart_class30_cost.png`), silent switches = zero spoken exam leaks.
  - **Slide 9**: Software Suite & Bilingual Learning Ecosystem — `light_learn.png` + `light_exports.png`, Web Console (`115200`), Android 128-language bridge, `100–300%` SAPI sound booster, `SmartFormatter`.
  - **Slide 10**: **DEDICATED FIELD VALIDATION — BERDO & Dhaka University (with Sightsavers)** — **ONLY main slide carrying BERDO, DU, and Sightsavers logos!** Real photos (`berdo_saidul_huq_testing.jpg`, `berdo_banner_samin.png`, `du-photo-1-plaque.png`, `du-photo-3-testing.jpg`), Md. Saidul Huq (2026 Independence Award, 2023 Ekushey Padak), DU Resource Centre est. 2007 co-sponsored by Sightsavers, live Perkins comparison & EN/Bangla chording.
  - **Slide 11**: Buy-to-Give Business Model & Unit Economics — `$30` list / `$15` landed cost / `$15` surplus (`70%` `$10.50` Impact Fund + `30%` `$4.50` Team), `$20` free rural unit (`1` free per `1.9` sold), `$200` Sponsor-a-Classroom 10-pack (`$0` team margin).
  - **Slide 12**: 22-Country Asia-Pacific Scale & 3-Year Targets — `chart_buy_to_give_3yr.png` (`500→2,000→5,000` sold; `236→945→2,362` free; `$70,875` Impact Fund), `210.9M` Blind+MSVI across 22 APAC economies, modular `BrailleEntry` + `JP1/J5` adaptability.
  - **Slide 13**: **BrailleBridge 2 — Future R&D: Passive-Pin Refreshable Display** — **Honestly labeled `Early-Stage R&D / Mini V0 Prototype + 3D Concept`**: `5` actuators for `36` friction-held pins (`3.6×` scale, power-free memory). Embeds **BOTH** extracted Folder 2 renders (`bb2_tablet_hero.png`, `bb2_miniv0_bridge_top.png` / `bb2_miniv0_cutaway_iso.png`) **AND** clean prototype photos (`proto_servos_clean.png`, `proto_motor_clean.png`), plus `chart_bb2_actuators.png` / open R&D next steps (`1×` miniaturization, bench metrics, Bangla, blind trials).
  - **Slide 14**: Roadmap, IP & APICTA Winning Edge — BB1 PCB v4 pilot → regional NGO/ministry rollout → BB2 bench characterization; Apache 2.0 + DPDT trademark; alignment with APICTA rubric (Market, Uniqueness, Functionalities, Tech Quality).
  - **Slide 15**: Memorable Human-Centered Closing & Thank You — 2-sentence conviction close + BrailleBridge branding + Q&A invitation.
- **Hidden Q&A Appendix Slides (`Slides 16–22`, marked `show="0"` in `.pptx` and `data-role="appendix"` in `.html`)**:
  - **A1 (Slide 16)**: BB1 Wiring Board v4 — 71-Pin Spec, DRC & `J5`/`JP1` Power Schematic (`view_top_2d.png`, `view_bottom_3d.png`)
  - **A2 (Slide 17)**: 6-Bit Chording Math & Hamming-Distance Analysis (`51` 1-dot English pairs, max 5 neighbors, decode-on-release proof)
  - **A3 (Slide 18)**: Cited 22-Country Asia-Pacific Rollout Summary (Tier 1/2/3 regional table, IAPB/WHO/UNESCO/Marrakesh/Power)
  - **A4 (Slide 19)**: 3-Year Buy-to-Give Financial Model & Pack Economics (`$28.50` realized vs `$30` list, `$200` Sponsor pack)
  - **A5 (Slide 20)**: Live Multi-ESP32 Telemetry & Failover Architecture (`BrailleBridge 2` & `3` MACs, WinRT BLE, USB `115200` failover, `74880` sanitizer, exam privacy)
  - **A6 (Slide 21)**: BrailleBridge 2 Mechanism & Full-Page Tablet Scaling (`bb2_miniv0_exploded.png`, `bb2_miniv0_cutaway_iso.png`, `bb2_pin_cross_section.png`, `bb2_tablet_cutaway.png`, `proto_servo_tilted_clean.png`, 6 open challenges)
  - **A7 (Slide 22)**: Field Validation Evidence & Bangla Bharati Verification Roadmap (BERDO metrics, DU photos `du-photo-2-brailler.png` & `du-photo-4-guided.jpg`, 52-entry Bharati table)

## Strict Design & Verification Rules (MUST PASS `verify_deck.py`)
1. **3-Second Readability**: On Slides 1–15, **every slide's body text MUST be `<= 35` words** and **zero paragraphs `> 2` sentences**! (Use clean 3–5 word bullets, crisp KPI callouts, clean data tables, diagram labels, and tiny bottom citation footers—tag non-body metadata/tables/footers cleanly and keep actual prose ultra-tight!)
2. **Editorial Anti-AI-Slop Visual Polish**: Warm Cream `#FAF6F0` / `#FFFDF9` canvas, Midnight Navy `#001242` headers/anchors, Bridge Orange `#FF7315` accents (with select dark-navy hero/closing slides `#001242` for dramatic rhythm). NO repetitive 3-column identical rounded boxes or glowing borders; vary editorial layouts (asymmetric hero splits, bold stat callouts, full-bleed product/diagram showcases, clean architectural tables).
3. **Strict Logo Isolation**: Official BrailleBridge logo on slides; **BERDO, DU, and Sightsavers logos ONLY on Slide 10 (and optionally A7)** — NEVER on Slides 1–9 or 11–15.
4. **Speaker Notes**: Populate meaningful, structured speaker notes on **all 15 main slides** (and Appendix jump hints on Slides 16–22) in `.pptx` (M4 will subsequently replace/sync the 15 main slide notes with the final timed pitch script).
5. **Self-Verify**: Run `python c:\Projects\braile_bridge\APICTA_Championship_Package\_e2e_tests\verify_deck.py` (with `--png-dir` rendering all 22 slides via PyMuPDF) and visually inspect key rendered PNGs via `view_file` to catch any overflow/clipping/overlap before handing off!

Write `progress.md` (`Last visited:` UTC) and `handoff.md` in `c:\Projects\braile_bridge\.agents\teamwork\worker_m3_deck\`, then notify `c7ac0ea3-7af9-4c71-8786-289d601f703f` via `send_message`.
