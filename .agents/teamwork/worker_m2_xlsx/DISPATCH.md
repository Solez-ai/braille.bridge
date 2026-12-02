# Task Assignment — Worker M2 (`worker_m2_xlsx`)

- **Working Directory**: `c:\Projects\braile_bridge\.agents\teamwork\worker_m2_xlsx`
- **Authoritative Request (READ IN FULL FIRST)**: `c:\Projects\braile_bridge\.agents\teamwork\ORIGINAL_REQUEST.md`
- **Project Scope & Contracts**:
  - `c:\Projects\braile_bridge\PROJECT.md`
  - `c:\Projects\braile_bridge\TEST_INFRA.md`
  - `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\research_22_countries.json`
  - `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\canonical_specs.json`

## Objective
Build the investor- and judge-ready **Cited 22-Country Asia-Pacific Expansion Sheet** inside `c:\Projects\braile_bridge\APICTA_Championship_Package\03_AsiaPacific_Expansion\`:
1. **`BrailleBridge_22_Country_AsiaPacific_Expansion.xlsx`** (`openpyxl`):
   - **Sheet 1: `22_Country_Matrix`**:
     - Header + **exact 22 distinct Asia-Pacific country rows** matching `research_22_countries.json` (`Bangladesh, India, Indonesia, Malaysia, Thailand, Vietnam, Sri Lanka, Pakistan, Nepal, Philippines, China, Hong Kong, Taiwan, Singapore, Brunei, Myanmar, Cambodia, Laos, Japan, South Korea, Australia, New Zealand`).
     - **ZERO blank cells** across every row and column (for Hong Kong's unsplit C&SD figure, put `N/A (HK C&SD combines seeing difficulty)` or `47,600 (combined)` rather than leaving blank, AND use exact numeric columns with clean handling so `SUM` formulas never produce `#VALUE!`).
     - Columns covering: `#`, `Economy`, `Region`, `APICTA Member`, `Entry Tier`, `Population (2025)`, `Blindness (2020)`, `MSVI (2020)`, `Combined Blind+MSVI`, `Blind+MSVI % Pop` (live Excel `=I/F` formula!), `Official Language(s)`, `Primary Braille Script(s) (UNESCO)`, `BB1 BrailleEntry Compatibility`, `WIPO Marrakesh Treaty`, `Mains Voltage & Plugs`, `Rural Electrification %`, `BB1 PCB v4 JP1/J5 Power Adaptability`, `Local NGO / Ministry Partner`, `Partner URL`, `Primary Statistical Sources & URLs`, `Illustrative Pilot Target (Y1–Y3 Units)` (clearly labeled as illustrative planning allocation summing via Excel `=SUM()`), `Est. Pilot Revenue ($28.50)` (`=units*28.50`), `Est. Impact Fund ($9.45)` (`=units*9.45`), `Rural Free Units Funded` (`=INT(ImpactFund/20)`).
     - Live Excel `=` summary/total rows (`=SUM(...)`, `=AVERAGE(...)`, `=COUNTIF(...)`, `>= 10` live Excel formulas).
     - Executive visual styling: `#001242` navy header row, `#FAF6F0` / `#FFFDF9` zebra rows, `#FF7315` accent summary row, frozen header (`freeze_panes`), auto-filter, column widths sized cleanly with `wrap_text=True` and row heights so zero text is truncated!
   - **Sheet 2: `Unit_Economics_3Yr_Model`**:
     - Full Buy-to-Give unit economics (`$30.00` list / `$28.50` realized avg, `~$11.70` parts / `$15.00` landed cost, `$15.00` list surplus → `70%` Impact Fund `$10.50` / `30%` Team `$4.50`, `$20.00` rural delivery cost), Package pricing table (Single `$30`, Starter 5 `$150`, Classroom 10 `$285`, School 25 `$675`, Sponsor-a-Classroom 10 `$200` with `$0` team margin), and 3-Year projection (`500 / 2,000 / 5,000` sold → `236 / 945 / 2,362` free units via live Excel `=` formulas!).
   - **Sheet 3: `Firmware_&_Power_Matrix`**:
     - `BrailleEntry` 6-bit script extensibility roadmap across UEB, Bharati (Bangla/Hindi/Tamil/etc.), Indonesian/Malay, Thai, Vietnamese, Sinhala, Urdu, Nepali, Filipino, CJK/Japanese/Korean, and `BB1 Wiring Board v4` `JP1` (`1-2` vs `2-3`) / `J5` (`S9V11F5`) regional power mapping.
   - **Sheet 4: `Citations_&_Methodology`**:
     - Full numbered source ledger (WHO 2026-02-10, GBD 2020 `PMC7820390`, South Asia `PMID:39637401`, World Bank `SP.POP.TOTL` & `EG.ELC.ACCS.RU.ZS`, IAPB Vision Atlas 2020, HK C&SD Report No. 63, Taiwan MOI, UNESCO/Perkins *World Braille Usage*, WIPO Marrakesh, APICTA member economies, WorldStandards, and all 22 NGO URLs).
2. **`BrailleBridge_22_Country_AsiaPacific_Expansion.docx`** (`python-docx`) & **`BrailleBridge_22_Country_AsiaPacific_Expansion.pdf`** (rendered cleanly via Chrome `--headless=new --print-to-pdf` from a print-CSS landscape HTML executive summary matching `#001242` / `#FAF6F0` / `#FF7315`!).
   - Must explicitly name and cover all 22 economies, methodology, Tier 1/2/3 rollout strategy, Braille script & `JP1/J5` hardware adaptability, Buy-to-Give 3-year totals, and complete citations.
3. Run `python c:\Projects\braile_bridge\APICTA_Championship_Package\_e2e_tests\verify_xlsx.py` to self-verify 100% pass, and visually inspect rendered PNGs of the `.pdf` pages via `pymupdf` + `view_file`!

Write `progress.md` (`Last visited:` UTC) and `handoff.md` in `c:\Projects\braile_bridge\.agents\teamwork\worker_m2_xlsx\`, then notify `c7ac0ea3-7af9-4c71-8786-289d601f703f` via `send_message`.
