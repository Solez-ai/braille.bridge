# Handoff Report — Survey Explorer 1

## 1. Observation
- **Website Brand & Assets (`c:\Projects\braile_bridge\website\`)**:
  - `style.css:13-35` defines `--midnight: #001242`, `--canvas: #FAF6F0`, `--white: #FFFDF9`, `--orange: #FF7315`, `--sans: 'Poppins'`, `--serif: 'Noto Serif'`, `--paragraph: 'Garet W05 Regular'`, `--bangla: 'Noto Sans Bengali'`.
  - `assets\logo\` contains 11 verified PNGs including `logo-braille.png` (`800×257` RGBA), `logo-braille-on-orange.png` (`800×257` RGBA), `logo-braille-orange.png` (`800×800` RGB), `logo-wordmark.png` (`800×240` RGBA), `logo-mark.png` (`478×485` RGBA), and favicons (`32×32`, `64×64`, `180×180`).
  - `assets\images\` contains 9 transparent PNGs (`hero-device.png` `1600×755`, `device-top-refined.png` `1400×651`, `shot-01/02/04/06/08/09/10`), with high-res JPEGs (`2304–3204 px` wide) in `assets\images\FIXED\`.
  - `assets\pcb\` contains 4 KiCad 3D raytraced PNGs (`view_iso_3d.png`, `view_top_3d.png`, `view_bottom_3d.png`, `view_esp32_3d.png`, all `1376×1040` RGBA), 1 2D composite (`view_top_2d.png` `2000×1754` RGB), and 5 SVGs (`pcb_2d_kicad.svg`, `layer_f_cu.svg`, `layer_b_cu.svg`, `layer_silk.svg`, `bb1_wiring_board_v4.svg`).
  - `newsection\BERDO\` contains `berdo-new-logo-Z-1.png` (`436×100`), award/fellowship marks (`একুশে_পদক.png`, `world-bank-logo.png`, `CBI_logo_DEF_RGB.png`, `Ashoka_logo.svg.webp`, `pngwing.com.png`), and 4 field photos in `MY PICS\` (note: `{A1BDCE99-11C5-469B-898C-038332B79CE4}.png` is JPEG-encoded `1600×917`). Video: `https://youtu.be/4cl6KOXK6Is`.
  - `newsection\DU\` contains `du-logo.webp` (`808×1024`), `sightsavers-logo.png` (`800×195`), and 4 field photos (`du-photo-1-plaque.png` `958×720`, `du-photo-2-brailler.png` `1024×624`, `du-photo-3-testing.jpg` `1024×617`, `du-photo-4-guided.jpg` `1024×605`). Video: `https://youtu.be/cBVkKMnPTk8`.
  - `index.html` and `llms.txt` list `~$11.70` parts BOM (`<$15` complete), Perkins `$600–$1,000+`, commercial digital `$1,000–$5,000+`, and BERDO's self-reported impact figures (`15,118` students reached by 2025, `1,548` books in 2025, `2,012` trained, `400` jobs). Zero WHO/IAPB/UNESCO external stats appear in `website\`.
- **Desktop Suite Screenshots (`C:\Users\Samin Yeasar\.gemini\antigravity\brain\892defb0-e231-43c2-8bb9-8fd64cc35d5d\light_*.png`)**:
  - Exactly 4 `1600×1000` RGB PNGs exist: `light_student.png`, `light_teacher.png`, `light_exports.png`, and `light_learn.png`, visually confirmed to match `braille-desktop/main.py` (`ThemePalette.LIGHT`).
- **Codebase, Firmware, Desktop & PCB (`c:\Projects\braile_bridge\`)**:
  - `APICTA_Championship_Package\` exists and is currently empty.
  - `braille-desktop\dist\BrailleBridge_v12.exe` (`37,974,510 bytes`) is built from `main.py` + `relay.py` + `protocol.py` + `BrailleBridge_v12.spec`. `relay.py:464-498,715-781` implements concurrent multi-ESP32 BLE NUS (`BrailleBridge 2` & `BrailleBridge 3`) with automatic USB serial failover (`115200` baud). `main.py:970-1161,2390-2465` implements Word-style Student Document Tabs.
  - `braile\braile.ino:22-145,164-165,396-482` implements the 54-entry `brailleDict` (Grade-1 English + Bharati Bangla + digits `1–0` + 9 math/punctuation symbols + 9 Bangla `কার`), decode-on-release (`DEFAULT_WINDOW_MS = 0`, `15 ms` debounce, `100+ WPM`), `Dots 4+5+6` (`500 ms`) language toggle, and `BBKeyboard.cpp:582-609` enforces ASCII-only BLE HID + UTF-8 BLE NUS / USB Serial streaming.
  - `hardware\bb1_wiring_board_v4\FINAL_REPORT_v4.md` and `exports\bb1_wiring_board_v4_pins.csv` confirm `66.0×52.0×1.2 mm` 2-layer FR-4, `0` ERC/DRC errors, `71` pins (`0` mismatches), `J5` (`1:VIN, 2:GND, 3:VOUT, 4:EN NC`), `JP1` (`1-2 AA direct <=6.5V`, `2-3 5V module 3-16V`), and `D1`/`D2` (`1N5819`).

## 2. Logic Chain
1. Cross-checking `website\index.html`, `braile\braile.ino`, `bb1_wiring_board_v4_pins.csv`, and `FINAL_REPORT_v4.md` establishes two authoritative corrections needed before slide/script/Q&A authoring:
   - Legacy `180 ms` chord-window copy remains in `website\index.html:342,526,562,1792`, whereas `braile.ino:164-165,250-251` and `index.html:1037,1307-1308,1817` prove current firmware uses **decode-on-release** (`DEFAULT_WINDOW_MS = 0`, `15 ms` debounce, `100+ WPM`). All new APICTA deliverables must cite decode-on-release (`15 ms` debounce, `100+ WPM`) and never the retired `180 ms` window.
   - Root `README.md:195-200,270-279,396-400` contains a stale GPIO/J5/J4 pin table; `braile.ino`, `bb1_wiring_board_v4_pins.csv`, `FINAL_REPORT_v4.md`, and `website/index.html` all agree 100% on `D1=14, D2=12, D3=13, D4=27, D5=26, D6=25, SPACE=33, SHIFT=32`, `J2.19=VIN`, and `J5=[1:VIN, 2:GND, 3:VOUT, 4:EN(NC)]`.
2. Because `website/` contains zero WHO/IAPB/UNESCO citations and the root codebase contains zero Hamming-distance calculations, external global/APAC statistics (R3) and 6-bit chord Hamming-distance metrics (Appendix) must be sourced from Survey Explorer 2's document review and/or external verified citations + deterministic bitmask math.
3. Because `{A1BDCE99-11C5-469B-898C-038332B79CE4}.png` in `BERDO\MY PICS\` is actually JPEG-encoded despite its `.png` filename, `python-pptx` / `Pillow` image embedding pipelines should read image bytes/format via Pillow or re-save safely rather than assuming PNG headers from the extension.

## 3. Caveats
- Survey Explorer 1 did not inspect `Indonesia Version Docs\1\`, `Indonesia Version Docs\2\`, `Downloads\BrailleBridge_Business_Model.docx`, or `C:\Projects\BrailleBridge2\BrailleBridge_Everything\` (assigned to Survey Explorer 2).
- `braile_bridge_2.ino` and `braile_bridge_3.ino` are live multi-ESP32 classroom demo firmwares that stream pre-scripted beginner Perkins Brailler paragraphs with simulated typos/backspaces (`SYSTEM:BKSP`) over BLE NUS (`BrailleBridge 2`, `BrailleBridge 3`) and USB Serial, whereas `braile/braile.ino` is the physical 8-switch hardware firmware (`BrailleBridge`). This distinction is vital for honest live-demo choreography and judge Q&A.
- External blindness/APAC statistics and BrailleBridge 2 Mini V0 R&D details remain outside this survey's scope.

## 4. Conclusion
All website brand tokens (`#001242`, `#FAF6F0`, `#FFFDF9`, `#FF7315`), 11 BrailleBridge logos, 9 BB1 hardware renders (+ 9 high-res JPEGs), 10 PCB v4 renders/SVGs, BERDO & Dhaka University/Sightsavers field assets, 4 `1600×1000` light-mode Desktop Suite screenshots, and the complete firmware/desktop/PCB v4 technical truth are verified and cataloged in `c:\Projects\braile_bridge\.agents\teamwork\teamwork_preview_explorer_survey_1\analysis.md`.

## 5. Verification Method
- Re-verify image dimensions and formats with Python Pillow (`python -X utf8` script inspecting `website\assets\**`, `website\newsection\**`, and `light_*.png`).
- Re-verify firmware/PCB facts by reading:
  - `c:\Projects\braile_bridge\braile\braile.ino` (lines 8–195, 396–554)
  - `c:\Projects\braile_bridge\braile\BBKeyboard.cpp` (lines 582–609)
  - `c:\Projects\braile_bridge\braille-desktop\relay.py` (lines 464–498, 715–781)
  - `c:\Projects\braile_bridge\braille-desktop\main.py` (lines 67–116, 970–1161, 2390–2465)
  - `c:\Projects\braile_bridge\hardware\bb1_wiring_board_v4\FINAL_REPORT_v4.md` & `exports\bb1_wiring_board_v4_pins.csv`
- Invalidation condition: any subsequent edit to `braile.ino`, `relay.py`, `main.py`, `website\index.html`, or `hardware\bb1_wiring_board_v4\` invalidates line numbers and counts recorded in `analysis.md`.
