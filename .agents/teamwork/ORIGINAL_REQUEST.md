# Original User Request

## Initial Request — 2026-11-30T11:37:15Z

Build a championship-grade APICTA international judging package for **BrailleBridge** (plus R&D roadmap **BrailleBridge 2**) in PowerPoint (`.pptx`), Interactive Web Deck (`.html`), PDF (`.pdf`), Word (`.docx`), and Excel (`.xlsx`) formats: (1) a 15-slide visual presentation plus post-"Thank You" Hidden Q&A Appendix Slides, (2) a razor-sharp 8:30–9:30 spoken APICTA pitch script with parallel live multi-ESP32 (`BrailleBridge 2` & `BrailleBridge 3`) demo choreography, (3) a cited 22-Country Asia-Pacific Expansion Sheet, and (4) a Top 20 Ruthless APICTA Judge Q&A Cheat Sheet.

Working directory: c:\Projects\braile_bridge\APICTA_Championship_Package
Integrity mode: development

## Reference Material & Mandatory Source Repositories
Before designing or writing any deliverable, inspect and extract verified facts, engineering specifications, and visual assets from:
1. **Website & Field Validation Assets (`c:\Projects\braile_bridge\website\`)**:
   - Official brand colors (`#001242` Midnight Navy primary, `#FAF6F0` / `#FFFDF9` Warm Cream canvas, `#FF7315` Bridge Orange accents) and official BrailleBridge logos (`website\assets\logo\`).
   - Polished BB1 product photography/renders (`website\assets\images\`) and BB1 Wiring Board v4 2D/3D renders (`website\assets\pcb\`).
   - Field-testing photos and partner logos in `website\newsection\BERDO\` (BERDO — founded 1991 by Independence Award & Ekushey Padak recipient Md. Saidul Huq) and `website\newsection\DU\` (Resource Centre for the Visually Impaired Students at Dhaka University Central Library, co-sponsored by Sightsavers).
   - Latest Light-mode Microsoft Word–style Desktop Suite screenshots in `C:\Users\Samin Yeasar\.gemini\antigravity\brain\892defb0-e231-43c2-8bb9-8fd64cc35d5d\light_*.png`.
2. **Indonesia Version Documents (`c:\Projects\braile_bridge\Indonesia Version Docs\1\` and `\2\`) & Business Model**:
   - Folder `1`: `BrailleBridge_Technical_Documentation.docx` (includes verified multi-ESP32 classroom testing & v4 buck-boost PCB), `BrailleBridge_Comparison.docx`, `BrailleBridge_Engineering_Design_Choices.docx`, and `C:\Users\Samin Yeasar\Downloads\BrailleBridge_Business_Model.docx` (`$30` Buy-to-Give model, `~$12` parts / `$15` landed unit cost, `70%` surplus to rural Impact Fund, `$200` Sponsor-a-Classroom pack).
   - Folder `2`: `BrailleBridge2_Research_Case_Study.docx` and `Early Stage Pre Development Beta Braille Bridge 2 Sketches - 3D Models Generated for Visual Inspection.pdf` — **extract and use the final BrailleBridge 2 visual renders/figures directly from these Folder `2` documents**.
3. **BrailleBridge 2 Complete Engineering Archive (`C:\Projects\BrailleBridge2\BrailleBridge_Everything\`)**:
   - Read `START_HERE.txt`, `5_Design_Document\braille_bridge_2_mini_v0.html`, and `docs\BrailleBridge2_Technical_Specification.docx`, and embed the physical prototype images (`crop_motor.jpg`, `crop_servo_tilted.jpg`, `crop_servos.jpg`) alongside the extracted Folder `2` final renders.

## Requirements

### R1. 15-Slide Visual APICTA Deck + Hidden Q&A Appendix Slides (`.pptx`, `.pdf`, and Interactive `.html`)
Deliver the presentation in all three Plan A/B/C formats—editable PowerPoint (`.pptx`), pixel-accurate `.pdf` export, and standalone offline-ready interactive `.html` deck—structured strictly around APICTA's judging rubric:
- **Main Deck (`Slides 1–15`)**: (1) Visual hook opening (zero intro fluff), (2) Who needs this & real problem backed strictly by cited external stats, (3) BrailleBridge solution in one visual glance, (4) Core engineering uniqueness vs. real commercial competitors (`~$12` BOM vs. `$600–$5,000` Perkins/refreshable displays, bilingual Grade-1 English + Bharati Bangla + Math, decode-on-release `100+ WPM`), (5) Subsystem & multi-ESP32 classroom architecture (`BrailleBridge 2` & `BrailleBridge 3` concurrent BLE + hybrid USB failover, BB1 Wiring Board v4 `J5`/`JP1` buck-boost power, exam privacy), (6) Dedicated **Field Validation Slide** featuring **BERDO** and **Dhaka University with Sightsavers** (partner/collab logos MUST appear ONLY on this dedicated slide and optional appendix, never scattered across other slides, whereas official **BrailleBridge** branding/logos appear consistently throughout the deck), (7) Buy-to-Give business model, unit economics, and global scalability, (8) Dedicated **BrailleBridge 2** future R&D slide (passive friction-held pins + shared moving actuator head, `5` actuators for `36` pins in Mini V0, power-free memory—honestly labeled with its true R&D / Mini V0 verification stage and showcasing both the extracted Folder `2` final images and `BrailleBridge_Everything` prototype photos), and (9) Memorable human-centered closing before a clean "Thank You" divider.
- **Hidden Appendix Slides (after Slide 15 / Thank You)**: Deep-dive backup slides ready to jump to during Q&A (BB1 Wiring Board v4 71-pin & DRC spec, chording math & Hamming-distance analysis, 22-country Asia-Pacific rollout table, 3-year Buy-to-Give financial table, live multi-ESP32 telemetry architecture, and BrailleBridge 2 mechanism breakdown).
- **Editorial Design & Anti-AI Slop Guardrails**: Minimal text per slide (3-second readable, zero 8-line paragraphs, zero buzzwords, human-designed editorial layout with striking visual hierarchy, clean diagrams, and simple comparison charts).

### R2. Razor-Sharp 9-Minute-30-Second APICTA Script & Parallel Multi-ESP32 Demo Choreography (`.docx` & `.pdf`)
Create a rehearsal-ready pitch script and second-by-second stage/demo choreography table (`.docx` + `.pdf`, and embedded in `.pptx` speaker notes) paced for **standing vocal projection at 8:45–9:30** so it finishes cleanly before the strict 10:00 APICTA cutoff. Open immediately with a 20-second human story/question (no "Hello my name is..." filler), choreograph the parallel live multi-ESP32 classroom demo (`BrailleBridge 2` and `BrailleBridge 3` typing simultaneously into separate Student Document Tabs in `BrailleBridge_v12.exe`), include Plan A / B / C seamless recovery cues if venue AV/BLE hiccups occur, and end with a powerful 2-sentence conviction close.

### R3. Cited 22-Country Asia-Pacific Expansion Sheet (`.xlsx`, `.docx`, & `.pdf`)
Deliver an investor- and judge-ready **22-Country Asia-Pacific Expansion Sheet** as a structured Excel workbook (`.xlsx`—ready to open instantly on laptop if challenged by a judge, just like past APICTA champions) plus formatted `.docx` and `.pdf` summary views. Cover 22 APICTA / Asia-Pacific economies (including Bangladesh, India, Indonesia, Malaysia, Thailand, Vietnam, Sri Lanka, Pakistan, Nepal, Philippines, China, Hong Kong, Taiwan, Singapore, Brunei, Myanmar, Cambodia, Laos, Japan, South Korea, Australia, and New Zealand) with **only real, cited external statistics** (WHO, IAPB Vision Atlas, UNESCO, national surveys), Braille script & firmware dictionary compatibility (`BrailleEntry` array extensibility across UEB, Bharati Braille scripts, Malay/Indonesian Braille, Thai, Vietnamese, etc.), BB1 Wiring Board v4 local battery/power adaptability (`JP1` / `J5`), unit economics, and local NGO/ministry entry strategy.

### R4. Top 20 Ruthless APICTA Judge Q&A Cheat Sheet (`.docx` & `.pdf`)
Deliver a formatted `.docx` and `.pdf` Q&A battle guide covering the 20 toughest international APICTA judge questions (skeptical *"What's actually new here?"* pushback, BERDO & Dhaka University/Sightsavers validation specifics, multi-ESP32 classroom scalability & Bluetooth interference, exam cheating/security, Bangla Braille verification roadmap, Buy-to-Give financial sustainability, hardware repairability, patent/open-source stance, and honest boundaries of BrailleBridge 2 R&D). Provide each question with: (a) a 1-sentence punchy answer, (b) a 3–4 line expanded evidence-backed answer, (c) the exact Appendix Slide ID to jump to, and (d) APICTA judge psychology / composure notes (never argue, acknowledge respectfully, pivot to proven local data).

### R5. Packaging & Downloads Delivery
Organize all generated deliverables cleanly inside `c:\Projects\braile_bridge\APICTA_Championship_Package` AND copy all final ready-to-present files (`.pptx`, `.pdf`, `.html`, `.xlsx`, `.docx`) to `C:\Users\Samin Yeasar\Downloads\APICTA_Championship_Package`.

## Acceptance Criteria

### Deck Structure, Visual Polish & Asset Verification
- [ ] Programmatic inspection of the `.pptx`, `.pdf`, and `.html` decks confirms **exactly 15 main slides** (`Slides 1–15`), followed by **at least 6 Q&A Appendix Slides** after the main sequence, with speaker notes populated on all 15 main slides in `.pptx`.
- [ ] Automated slide-text audit confirms **zero paragraphs (>2 consecutive sentences)** on any of Slides 1–15 and **<= 35 body words per main slide** (excluding chart/diagram/table labels and tiny citation footers) so every slide passes the 3-second readability test.
- [ ] Automated asset audit confirms: (a) official BrailleBridge logo/branding (`#001242`, `#FAF6F0`, `#FF7315`) is applied across the deck, (b) **BERDO, Dhaka University, and Sightsavers logos appear ONLY on the single dedicated Field Validation slide** (and optional appendix) and on zero other main slides, and (c) the **BrailleBridge 2** slide(s) embed **both** final images extracted from `c:\Projects\braile_bridge\Indonesia Version Docs\2\` and prototype photos (`crop_motor.jpg`, `crop_servo_tilted.jpg`, or `crop_servos.jpg`) from `C:\Projects\BrailleBridge2\BrailleBridge_Everything\`.
- [ ] Every slide of the exported presentation PDF is rendered to high-resolution PNG images and audited slide-by-slide by an independent visual-review subagent against an explicit rubric: zero text overflow/clipping, zero overlapping shapes/labels, strong contrast, human-crafted editorial layout (no generic 3-column identical AI rounded cards or glowing borders), and legible charts/diagrams.

### Accuracy, Timing & Supporting Deliverables Verification
- [ ] **Zero fabricated metrics audit**: Automated + independent reviewer cross-check confirms every external statistic, competitor price, BOM figure, and prototype claim across all deliverables cites a real, verifiable source (`WHO`, `IAPB`, `BMJ Open`, published list prices, or repository docs) and explicitly states honest prototype/verification status (especially distinguishing production-tested BB1 + multi-ESP32 classroom suite from early-stage R&D BrailleBridge 2 / Mini V0).
- [ ] Programmatic word-count and timestamp check on the APICTA Script confirms **1,050–1,250 spoken words** with cumulative timestamps finishing between **8:30 and 9:30**, opening with a <= 25-second story hook (zero "My name is..." intro fluff), parallel multi-ESP32 demo cues, Plan A/B/C fallback actions, and a 2-sentence conviction close.
- [ ] Programmatic `openpyxl` check on the 22-Country Expansion `.xlsx` workbook confirms **22 distinct Asia-Pacific country rows**, zero blank cells, explicit source citations per country, Braille script mapping, and unit economics formulas/columns.
- [ ] Programmatic check on the Top 20 Judge Q&A Cheat Sheet confirms **20 numbered questions**, each containing a 1-line direct answer, a <= 4-sentence expanded answer, and a valid reference to an existing Appendix Slide number.
- [ ] File-existence and non-zero byte check confirms all final `.pptx`, `.pdf`, `.html`, `.xlsx`, and `.docx` deliverables exist in both `c:\Projects\braile_bridge\APICTA_Championship_Package` and `C:\Users\Samin Yeasar\Downloads\APICTA_Championship_Package`.

## Follow-up — 2026-11-30T12:48:27Z

URGENT USER FEEDBACK ON SLIDE DESIGN — ACTION REQUIRED BEFORE FINALIZING DECK:

The user reviewed the current slide previews and gave direct feedback:
"The slides are Way too UGLY, take inspo of style from my presentation `c:\Projects\braile_bridge\Indonesia Version Docs\BB FINAL PPT.pptx`"

MANDATORY DESIGN OVERHAUL INSTRUCTIONS FOR ORCHESTRATOR & DECK WORKER:
1. Immediately inspect `c:\Projects\braile_bridge\Indonesia Version Docs\BB FINAL PPT.pptx` (8-slide widescreen 13.33x7.5 deck, 2.2 MB):
   - Export all 8 slides of `BB FINAL PPT.pptx` to high-res PNGs (using PowerPoint COM `Slide.Export` or PDF->PyMuPDF) AND inspect every slide visually via `read_file`!
   - Extract its exact design DNA via `python-pptx` (exact background colors, font families, title/eyebrow/body sizes & weights, line spacing, margins, image framing/cropping, accent lines/badges, table/comparison styling, and logo placement).
2. Completely redesign and rebuild the 15-Slide Main Deck + Hidden Q&A Appendix Slides (`.pptx`, `.pdf`, and `.html`) so the entire presentation authentically adopts and extends the exact visual style, typography, spatial rhythm, clean whitespace, and editorial polish of `BB FINAL PPT.pptx` (zero ugly/boxy programmatic `python-pptx` default shapes, zero cramped boxes, zero AI-looking clutter). You can even clone/use `BB FINAL PPT.pptx`'s master/theme or exact shape/typography language directly!
3. Keep all mandatory content & acceptance criteria intact:
   - 15 main slides + >=6 post-"Thank You" Q&A Appendix slides, <=35 body words per main slide, zero prose paragraphs, 100% cited metrics.
   - Official BrailleBridge logo/branding throughout; BERDO + Dhaka University & Sightsavers partner logos strictly isolated to the single dedicated Field Validation slide (plus optional appendix).
   - Dedicated BrailleBridge 2 R&D slide(s) honestly labeled and embedding BOTH extracted final figures from `Indonesia Version Docs\2\` and prototype photos from `C:\Projects\BrailleBridge2\BrailleBridge_Everything\`.
4. During M5 visual verification, the independent visual-review subagent MUST compare the new rendered slide PNGs directly against the exported PNGs of `BB FINAL PPT.pptx` to verify cohesive aesthetic parity and championship-grade visual quality before syncing final deliverables to `C:\Users\Samin Yeasar\Downloads\APICTA_Championship_Package`.

## Follow-up — 2026-11-30T12:59:26Z

CRITICAL USER UPDATE — SUPERSEDES PREVIOUS SLIDE DESIGN & IMAGE RULES ("LOCK IN"):

The user just gave a crystal-clear, simplified directive for the presentation deck (`R1` + `Acceptance Criteria`):
"You know what make a plain presentation with my Logos and Color branding and Just write the contents and layouts and add the images, with no Design I will design BY HAND, just make a presentation where there are 15 Slides with the exact needed Content in them. One more thing, every image needs transparent background and DOnt include my IRL berdo Images and those random Motor images of bb2, LOCK IN cuh"

MANDATORY UPDATED RULES FOR ORCHESTRATOR, DECK BUILDER (`worker_m3_deck_v2`), AND E2E VERIFIER (`_e2e_tests/`):

1. **PLAIN, CLEAN, HAND-EDITABLE PRESENTATION (NO HEAVY DESIGN / NO DECORATIVE SHAPES)**:
   - Do NOT draw decorative boxes, cards, background rectangles, heavy borders, badges, or complex graphic overlays! The user wants to design the visual styling **BY HAND** in PowerPoint.
   - Build a clean, plain, well-structured widescreen `.pptx` (plus `.pdf` and `.html` exports) using ONLY:
     - Clean slide background (`#FAF6F0` or `#FFFFFF`, or clean `#001242` Navy title/divider if needed, using official brand palette `#001242` Navy, `#FF7315` Orange, `#FAF6F0` Cream).
     - Official **BrailleBridge logo** (transparent PNG) cleanly positioned.
     - Clean, editable PowerPoint native text boxes and simple native tables/charts in clear layout columns with the **exact championship APICTA content** across the **15 Main Slides** (plus clean post-"Thank You" Hidden Q&A Appendix slides so Q&A slide jumps work).

2. **EVERY SINGLE EMBEDDED IMAGE MUST HAVE A TRANSPARENT BACKGROUND (`RGBA` PNG)**:
   - Every image placed into the presentation (logos, BB1 product renders from `website\assets\images\`, v4 PCB renders from `website\assets\pcb\`, extracted final BB2 renders from `Indonesia Version Docs\2\`, partner logos on the validation slide, and any generated charts saved with `transparent=True`) MUST be a **true transparent-background RGBA PNG** (if a source image such as an extracted BB2 figure or partner logo has a solid white/cream background, cleanly convert its background to transparent `alpha=0` via Pillow/numpy and verify genuine transparency programmatically!).

3. **STRICT IMAGE EXCLUSIONS — DO NOT INCLUDE IRL PHOTOS OR BB2 MOTOR PHOTOS**:
   - **ZERO IRL BERDO / DU photos**: Do NOT embed `website\newsection\BERDO\MY PICS\*` or `du-photo-*` IRL photographs anywhere in the deck! On the dedicated Field Validation slide (BERDO + Dhaka University with Sightsavers), place ONLY the clean transparent-background institutional logos (`BERDO`, `Dhaka University`, `Sightsavers` — isolated strictly to that slide) and the crisp verified validation text.
   - **ZERO random BB2 motor/servo photos**: Do NOT embed `crop_motor.jpg`, `crop_servo_tilted.jpg`, or `crop_servos.jpg` anywhere in the deck! This explicitly overrides the earlier requirement to include `crop_motor`/`crop_servo` photos. On the BrailleBridge 2 slide(s), use **ONLY** the clean final BrailleBridge 2 3D/mechanism visuals from `Indonesia Version Docs\2\` (rendered with **transparent backgrounds**).

4. **UPDATE `_e2e_tests/` IMMEDIATELY TO MATCH**:
   - Update any automated E2E test in `_e2e_tests/` so that:
     - It asserts **every** embedded image in the `.pptx` is a PNG with an active alpha channel (`RGBA` / transparent background pixels > 0).
     - It asserts **zero** IRL BERDO/DU photos and **zero** `crop_motor`/`crop_servo` images are present in the deck.
     - It checks clean plain layout structure (15 main slides + Q&A appendix, <=35 body words per main slide, zero prose paragraphs, BrailleBridge branding, partner logos isolated to the Field Validation slide, and speaker notes populated).
