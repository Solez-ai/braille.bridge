# Task Assignment — E2E Verification & Audit Orchestrator (`e2e_test_orch`)

- **Working Directory**: `c:\Projects\braile_bridge\.agents\teamwork\e2e_test_orch`
- **Parent Orchestrator**: `c7ac0ea3-7af9-4c71-8786-289d601f703f` (`teamwork_preview_orchestrator_1`)
- **Authoritative Request (READ IN FULL FIRST)**: `c:\Projects\braile_bridge\.agents\teamwork\ORIGINAL_REQUEST.md`
- **Project Scope Document**: `c:\Projects\braile_bridge\PROJECT.md`

## Scope: Independent E2E Verification Suite (`TEST_INFRA.md` & `TEST_READY.md`)
Independently from Implementation implementation code, design and build a comprehensive, automated opaque-box acceptance verification suite under `c:\Projects\braile_bridge\APICTA_Championship_Package\_e2e_tests\` (which will be run against final deliverables in Milestone M5 and cleaned/excluded before final Downloads mirror) covering EVERY acceptance criterion in `ORIGINAL_REQUEST.md`:
1. **`verify_deck.py`**:
   - Inspects `.pptx` (`python-pptx`), `.pdf` (`pymupdf`), and `.html` (DOM/slide structure): confirms **exactly 15 main slides** (`Slides 1–15`) + **>= 6 Hidden Q&A Appendix slides** (`Slides 16–22+`) after Slide 15.
   - Confirms speaker notes populated on **all 15 main slides** in `.pptx`.
   - Audits slide text on Slides 1–15: **zero paragraphs (>2 consecutive sentences)** and **`<= 35` body words per main slide** (excluding chart/diagram/table labels and tiny citation footers).
   - Audits visual/asset rules: official BrailleBridge branding (`#001242`, `#FAF6F0`/`#FFFDF9`, `#FF7315`); BERDO/DU/Sightsavers logos ONLY on Slide 10 (Field Validation) and optional appendix, NEVER on Slides 1–9 or 11–15; BB2 slide embeds BOTH Folder 2 renders AND prototype photos (`crop_motor` / `crop_servos` / `crop_servo_tilted`).
   - Renders every page of the exported presentation `.pdf` to high-resolution PNG images (`200 DPI`) via PyMuPDF into a verification output directory for slide-by-slide visual inspection.
2. **`verify_script.py`**:
   - Inspects the APICTA Script `.docx` & `.pdf` (and `.pptx` speaker notes): confirms **1,050–1,250 spoken words**, cumulative timestamps finishing between **8:30 and 9:30**, `<= 25s` story hook opening (zero `"My name is"` / `"Hello everyone"` filler), parallel `BrailleBridge 2` & `BrailleBridge 3` + `BrailleBridge_v12.exe` demo cues, Plan A/B/C fallback actions, and 2-sentence conviction close.
3. **`verify_xlsx.py`**:
   - Uses `openpyxl` (with `data_only=False` and `data_only=True` check / formula verification) on the 22-Country Expansion `.xlsx`: confirms **22 distinct Asia-Pacific country rows** (including all 22 named economies), **zero blank cells**, explicit source citations per country, Braille script mapping, `JP1`/`J5` power adaptability, and live Excel unit economics formulas; also checks `.docx` & `.pdf` counterparts exist and are non-empty.
4. **`verify_qa.py`**:
   - Inspects Top 20 Judge Q&A Cheat Sheet `.docx` & `.pdf`: confirms **20 numbered questions**, each containing a 1-sentence punchy answer, a `<= 4`-sentence expanded answer, a valid Appendix Slide ID (`A1–A7` / `Slide 16–22` matching the actual deck), and judge psychology/composure notes.
5. **`verify_package_and_citations.py`**:
   - Checks zero legacy errors (`180 ms` presented as current, `$44,850` typo, stale `README` GPIO pinout, unverified claims on BB2 Mini V0) and verifies all final files exist with non-zero bytes in BOTH `c:\Projects\braile_bridge\APICTA_Championship_Package\` and `C:\Users\Samin Yeasar\Downloads\APICTA_Championship_Package\`.

Follow the Project Pattern (`TEST_INFRA.md` → Worker/Test-Writer → Reviewer → Challenger → Auditor → publish `TEST_READY.md` at `c:\Projects\braile_bridge\TEST_READY.md`), then send completion report + `handoff.md` path to parent `c7ac0ea3-7af9-4c71-8786-289d601f703f`.
