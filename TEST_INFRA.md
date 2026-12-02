# TEST_INFRA.md — BrailleBridge APICTA Championship Package E2E Verification Architecture

**Authoritative Sources**:
- `c:\Projects\braile_bridge\.agents\teamwork\ORIGINAL_REQUEST.md` (R1–R5 & Acceptance Criteria)
- `c:\Projects\braile_bridge\PROJECT.md` (Authoritative Truth Reconciliations, Slide ID Contract, Code Layout)

---

## 1. Architecture Overview

The E2E verification suite is an **opaque-box, requirement-driven** automated test harness located at:
- `c:\Projects\braile_bridge\APICTA_Championship_Package\_e2e_tests\`

It inspects the **actual delivered artifacts** (`.pptx`, `.pdf`, `.html`, `.docx`, `.xlsx`) independently of the generation scripts that created them. The suite outputs structured JSON reports and human-readable diagnostics, and exports 200 DPI PNG renders of every presentation PDF slide for independent visual inspection.

> **Delivery Exclusion Rule**: `_e2e_tests/` is a verification directory inside `APICTA_Championship_Package\`. It must **never** be copied to the clean presentation mirror `C:\Users\Samin Yeasar\Downloads\APICTA_Championship_Package\`.

### Directory Layout
```text
c:\Projects\braile_bridge\APICTA_Championship_Package\_e2e_tests\
├── common.py                         # Shared constants, truth tables, transparent PNG check, exclusion hashers
├── verify_deck.py                    # R1: .pptx / .pdf / .html structure, transparent PNGs, strict exclusions, Slide 13 BB2, 200 DPI PNGs
├── verify_script.py                  # R2: .docx / .pdf spoken word count, timestamps, hook, multi-ESP32 cues, Plan A/B/C, close
├── verify_xlsx.py                    # R3: .xlsx 22 APAC countries, zero blanks, citations, scripts, JP1/J5, live '=' formulas, .docx/.pdf
├── verify_qa.py                      # R4: .docx / .pdf Top 20 Q&A structure, sentence limits, Appendix Slide IDs, composure notes
├── verify_package_and_citations.py   # R5 + Accuracy: dual-location file existence/parity + stale/legacy error scan
└── run_all_e2e.py                    # Master orchestrator running all 5 verifiers -> JSON + summary exit code
```

Unit self-tests (using synthetic pass/fail fixtures generated in `tmp_path` via `pytest`) live inside the test-writer workspace:
- `c:\Projects\braile_bridge\.agents\teamwork\test_writer_e2e_v2\test_e2e_suite_v2.py`

---

## 2. Dependencies & Tooling

Verified in system Python 3.10 (`C:\Program Files\Python310\python.exe`):
- `python-pptx` (`.pptx` inspection: slides, shapes, tables, speaker notes, embedded media, RGB colors)
- `pymupdf` (`fitz`, `.pdf` page count, text extraction, 200 DPI PNG rendering — zero Poppler dependency)
- `beautifulsoup4` + `lxml` (`.html` interactive deck DOM parsing, style/color inspection, image/alt/hash checks)
- `python-docx` (`.docx` paragraphs & tables extraction for Script, Expansion Summary, and Judge Q&A)
- `openpyxl` (`.xlsx` workbook inspection with `data_only=False` for live `=` formulas and `data_only=True` for formula errors)
- `Pillow` (`PIL`, PNG `RGBA` alpha-channel transparency verification + 200 DPI PNG validation)
- `pytest` (synthetic self-test suite execution)

---

## 3. Acceptance Thresholds & Rubric Traceability Matrix

| ID | Requirement / Acceptance Criterion | Verifier Script | Exact Pass Threshold / Assertion |
|---|---|---|---|
| **AC-1.1** | Main + Appendix Slide Count Parity (`.pptx`, `.pdf`, `.html`) | `verify_deck.py` | `.pptx` slide count == `.pdf` page count == `.html` slide count; **exactly 15 main slides** (`Slides 1–15`) + **>= 6 appendix slides** (`Slides 16–21+`, total `>= 21`). Supports plain, hand-editable text-box layouts (zero decorative cards/shapes required). |
| **AC-1.2** | Speaker Notes Completeness | `verify_deck.py` | `.pptx` Slides 1–15 all have `has_notes_slide == True` and non-empty stripped notes text (`>= 10` chars). |
| **AC-1.3** | 3-Second Readability (`<= 35` body words, `0` paragraphs `>2` sentences) | `verify_deck.py` | On Slides 1–15 in `.pptx` and `.html`: every paragraph has `<= 2` sentences (decimal/abbreviation-safe splitter), and per-slide body words `<= 35` (excluding slide title/kicker, table cells, chart/diagram labels, and tiny bottom citation footers). |
| **AC-1.4** | Official Brand Palette & BrailleBridge Logo | `verify_deck.py` | `#001242` (Midnight Navy), `#FF7315` (Bridge Orange), and `#FAF6F0`/`#FFFDF9`/`#FFFFFF` (Cream/White canvas) verified across `.pptx` XML and `.html` CSS/styles; official transparent **BrailleBridge** logo present in Slides 1–15. |
| **AC-1.5** | Partner Logo Isolation Rule | `verify_deck.py` | BERDO, Dhaka University, and Sightsavers logos (detected via SHA256 hash against `website/newsection/{BERDO,DU}` & `_build/assets/logos/partners/`, image `alt`/`name`/filename) appear **ONLY on Slide 10** (and optionally Appendix `16+`) and on **zero** slides in `1–9` or `11–15`. |
| **AC-1.6** | Mandatory Transparent RGBA PNGs | `verify_deck.py` | **Every** embedded image in `.pptx` (`shape.image.blob`) and `.html` (`<img>` base64/local file) MUST be a `PNG` in `RGBA` (or `LA`/`PA`) mode with genuine transparent pixels (`alpha < 250` > `0.5%` of image area). Opaque RGB/JPEG/opaque-RGBA images fail immediately. |
| **AC-1.7** | Mandatory Strict Image Exclusions (ZERO IRL & ZERO Motor/Servo Photos) | `verify_deck.py` | **Zero** IRL BERDO/DU photos (`website\newsection\BERDO\MY PICS\*`, `website\newsection\DU\du-photo-*`, `_build\assets\field\*`) and **zero** BB2 motor/servo photos (`C:\Projects\BrailleBridge2\BrailleBridge_Everything\crop_*.jpg`, `_build\assets\bb2\proto_*`) anywhere in `.pptx` or `.html` (checked via SHA256 hash + filename/alt patterns). |
| **AC-1.8** | BrailleBridge 2 Folder 2 Visuals (Slide 13) | `verify_deck.py` | Slide 13 embeds `>= 1` clean transparent Folder 2 BB2 visual render (`Indonesia Version Docs\2\`) + honest `Mini V0 / Early R&D` stage text, **without** requiring or allowing `crop_motor`/`crop_servo`. |
| **AC-1.9** | 200 DPI PNG Export for Visual Audit | `verify_deck.py` | Every page of `.pdf` rendered to `slide_01.png` .. `slide_NN.png` at `200 DPI` via PyMuPDF in `--png-dir`; each PNG verified non-empty and readable via Pillow. |
| **AC-2.1** | Script Spoken Word Count & Duration | `verify_script.py` | Spoken words (excluding stage/timing directions) between **1,050 and 1,250** inclusive; cumulative section timestamps end between **8:30 (510s)** and **9:30 (570s)** inclusive. |
| **AC-2.2** | Story Hook & Zero Intro Fluff | `verify_script.py` | First timing segment ends at `<= 0:25`; opening lines contain zero intro fluff (`"my name is"`, `"hello everyone"`, `"good morning judges"`, `"we are team"`, etc.). |
| **AC-2.3** | Parallel Multi-ESP32 Demo, Plan A/B/C & Close | `verify_script.py` | Mentions `BrailleBridge 2`, `BrailleBridge 3`, `BrailleBridge_v12.exe`, and `Student` tab/simultaneous demo cues; contains explicit `Plan A`, `Plan B`, and `Plan C` fallback cues; closing spoken block contains **2 sentences**. |
| **AC-3.1** | 22 Asia-Pacific Economies & Zero Blanks | `verify_xlsx.py` | Workbook (`data_only=False`) contains **22 distinct data rows** matching all 22 named economies in `ORIGINAL_REQUEST.md` R3 (`Bangladesh` through `New Zealand`); **0 blank cells** across all required columns of the 22 country rows. |
| **AC-3.2** | Citations, Braille Scripts, `JP1`/`J5`, Live Formulas | `verify_xlsx.py` | Explicit source citation column populated for every country (`WHO`/`IAPB`/`UNESCO`/national source); Braille script mapping column; `JP1`/`J5` power column; **>= 5 live Excel `=` formulas** present (`data_only=False`) with zero `#REF!`/`#DIV/0!`/`#VALUE!`/`#NAME?` errors (`data_only=True`). Counterpart `.docx` and `.pdf` exist, are non-empty, and reference all 22 economies. |
| **AC-4.1** | Top 20 Judge Q&A Structure & References | `verify_qa.py` | Both `.docx` and `.pdf` exist and are non-empty; **exactly 20 numbered questions** (`Q1–Q20` / `1.–20.`); every question includes: (a) **1-sentence** punchy answer, (b) **<= 4-sentence** expanded answer, (c) valid Appendix Slide ID (`A1–A7` / `Slide 16–22` matching actual deck), and (d) judge composure note. |
| **AC-5.1** | Stale/Legacy Truth Reconciliation Audit | `verify_package_and_citations.py` | Across all deliverables: zero uncontextualized `180 ms` chord-window claims as current; zero `~52 WPM` current-cap claims; zero `$44,850` arithmetic typo; zero `J4.19` stale pinout or swapped `D1=12, D2=14` / `SHIFT=23`; zero `70% of revenue` error; zero `TBD`/`TODO`/`PLACEHOLDER` markers; zero false claims that BB2 Mini V0 is blind-reader-tested or 40×25 shipped hardware. |
| **AC-5.2** | Dual-Location Packaging & Byte Parity | `verify_package_and_citations.py` | All 10 required deliverables (`.pptx`, `.pdf`, `.html`, `.xlsx`, `.docx`) exist with `size > 0` and identical byte counts in both `APICTA_Championship_Package\` and `C:\Users\Samin Yeasar\Downloads\APICTA_Championship_Package\`. Downloads mirror contains zero `_e2e_tests/` or `_build/` staging artifacts. |

---

## 4. Running the Suite

Run all E2E checks in one command:
```powershell
python c:\Projects\braile_bridge\APICTA_Championship_Package\_e2e_tests\run_all_e2e.py `
  --pkg-dir c:\Projects\braile_bridge\APICTA_Championship_Package `
  --downloads-dir "C:\Users\Samin Yeasar\Downloads\APICTA_Championship_Package" `
  --png-dir c:\Projects\braile_bridge\APICTA_Championship_Package\_build\e2e_slide_pngs
```

During pre-delivery milestone verification (before copying to `Downloads`), pass `--skip-downloads`.

Run individual verifiers (each supports `--help` and `--json`):
```powershell
python c:\Projects\braile_bridge\APICTA_Championship_Package\_e2e_tests\verify_deck.py --help
python c:\Projects\braile_bridge\APICTA_Championship_Package\_e2e_tests\verify_script.py --help
python c:\Projects\braile_bridge\APICTA_Championship_Package\_e2e_tests\verify_xlsx.py --help
python c:\Projects\braile_bridge\APICTA_Championship_Package\_e2e_tests\verify_qa.py --help
python c:\Projects\braile_bridge\APICTA_Championship_Package\_e2e_tests\verify_package_and_citations.py --help
```

Run synthetic unit self-tests for the E2E suite itself:
```powershell
python -m pytest c:\Projects\braile_bridge\.agents\teamwork\test_writer_e2e_v2\test_e2e_suite_v2.py -v
```

