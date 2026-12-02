# Task Assignment — E2E Test Writer (`test_writer_e2e`)

- **Working Directory**: `c:\Projects\braile_bridge\.agents\teamwork\test_writer_e2e`
- **Authoritative Request (READ IN FULL FIRST)**: `c:\Projects\braile_bridge\.agents\teamwork\ORIGINAL_REQUEST.md`
- **Project Plan**: `c:\Projects\braile_bridge\PROJECT.md`

## Objective
Design and build the automated opaque-box E2E verification suite under `c:\Projects\braile_bridge\APICTA_Championship_Package\_e2e_tests\` AND publish `c:\Projects\braile_bridge\TEST_INFRA.md` + `c:\Projects\braile_bridge\TEST_READY.md`.
Wait for `python-pptx` / `openpyxl` if not yet installed (or check/run syntax checks cleanly; do NOT modify product deliverables, ONLY create `_e2e_tests/` scripts, `TEST_INFRA.md`, and `TEST_READY.md`).

Required verification scripts under `c:\Projects\braile_bridge\APICTA_Championship_Package\_e2e_tests\`:
1. **`verify_deck.py`**:
   - Accepts `--pptx`, `--pdf`, `--html`, `--png-dir`.
   - Verifies `.pptx` (`python-pptx`), `.pdf` (`pymupdf`), and `.html` (parses slide sections) all have **15 main slides** (`Slides 1–15`) + **>= 6 Q&A Appendix slides** (`Slides 16–22+`).
   - Verifies `.pptx` speaker notes are non-empty on **all 15 main slides**.
   - Verifies main slide body text on Slides 1–15: **zero paragraphs (>2 consecutive sentences)** and **`<= 35` body words per main slide** (excluding chart/diagram/table labels and tiny citation footers—design clean explicit tag/marker awareness OR structured shape classification while still checking actual rendered text!).
   - Checks brand palette (`#001242`, `#FAF6F0`/`#FFFDF9`, `#FF7315`) in `.pptx` and `.html`.
   - Checks BERDO/DU/Sightsavers partner logos appear ONLY on Slide 10 (Field Validation) and optional Appendix, NEVER on Slides 1–9 or 11–15 (inspects image hashes/filenames/alt-text across `.html` and `.pptx`).
   - Checks BB2 slide (`Slide 13`) embeds BOTH Folder 2 renders and prototype photos (`crop_motor`/`crop_servos`/`crop_servo_tilted` or their clean staged filenames).
   - Renders every page of `.pdf` to `200 DPI` PNG in `--png-dir` via `pymupdf`.
2. **`verify_script.py`**:
   - Checks APICTA Script `.docx` (and `.pdf` text via `pymupdf`): total **spoken** word count (excluding stage/timing cues) is **1,050–1,250**, cumulative timestamps finish between **8:30 and 9:30**, opening story hook ends at `<= 0:25` with zero `"my name is"` / `"hello everyone"` filler, contains parallel `BrailleBridge 2` & `BrailleBridge 3` + `BrailleBridge_v12.exe` cues, Plan A/B/C fallback actions, and 2-sentence conviction close.
3. **`verify_xlsx.py`**:
   - Inspects `.xlsx` via `openpyxl` (`data_only=False`): verifies **22 distinct Asia-Pacific country rows** matching all 22 named economies in `ORIGINAL_REQUEST.md` R3, **zero blank cells** across the country table, explicit cited source column per country, Braille script mapping, `JP1`/`J5` power column, and live Excel `=` formulas for unit economics / projections; checks `.docx` and `.pdf` counterparts exist and are non-empty.
4. **`verify_qa.py`**:
   - Inspects Top 20 Judge Q&A `.docx` & `.pdf`: verifies **20 numbered questions**, each with 1-sentence punchy answer, `<= 4`-sentence expanded answer, valid Appendix Slide ID (`A1–A7` / `Slide 16–22`), and judge composure notes.
5. **`verify_package_and_citations.py`**:
   - Scans deliverables for prohibited stale/error strings presented as current (`180 ms` chord window as current, `$44,850` typo, `J4.19` stale pinout) and verifies all final `.pptx`, `.pdf`, `.html`, `.xlsx`, `.docx` files exist with non-zero bytes in BOTH `c:\Projects\braile_bridge\APICTA_Championship_Package\` and `C:\Users\Samin Yeasar\Downloads\APICTA_Championship_Package\`.
6. **`run_all_e2e.py`**:
   - Orchestrates all 5 verifiers, prints JSON + human summary, exits 0 only if all pass.

Write unit self-tests for `_e2e_tests/` (testing on synthetic temp inputs in your working dir), publish `TEST_INFRA.md` and `TEST_READY.md`, write `progress.md` (`Last visited:` UTC) & `handoff.md`, and report to `c7ac0ea3-7af9-4c71-8786-289d601f703f`.

## 2026-11-30T11:50:48Z
Mission: Build opaque-box E2E verification suite under `c:\Projects\braile_bridge\APICTA_Championship_Package\_e2e_tests\`, publish `TEST_INFRA.md` and `TEST_READY.md`, self-test with synthetic unit tests in `c:\Projects\braile_bridge\.agents\teamwork\test_writer_e2e\`, write `progress.md` and `handoff.md`, and report to `c7ac0ea3-7af9-4c71-8786-289d601f703f`.
