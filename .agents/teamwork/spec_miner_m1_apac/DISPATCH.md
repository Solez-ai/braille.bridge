# Task Assignment — Spec Miner M1 (`spec_miner_m1_apac`)

- **Working Directory**: `c:\Projects\braile_bridge\.agents\teamwork\spec_miner_m1_apac`
- **Authoritative Request (READ IN FULL FIRST)**: `c:\Projects\braile_bridge\.agents\teamwork\ORIGINAL_REQUEST.md`
- **Project Plan**: `c:\Projects\braile_bridge\PROJECT.md`
- **Survey References**:
  - `c:\Projects\braile_bridge\.agents\teamwork\teamwork_preview_explorer_survey_2\analysis.md`
  - `c:\Projects\braile_bridge\.agents\teamwork\teamwork_preview_explorer_survey_3\analysis.md`

## Objective
Gather and verify **100% real, cited external statistics** (ZERO fabricated or guessed numbers!) using `search_web` and `read_url_content`, writing the verified dataset to:
`c:\Projects\braile_bridge\APICTA_Championship_Package\_build\research_22_countries.json`

Must include:
1. **Primary-source verification for Slide 2 (Problem & Literacy)**:
   - Verify NFB (*The Braille Literacy Crisis in America*, 2009) / AFB primary citations for US Braille literacy (~10% vs ~50–60% in 1960s) and employment (~90% of employed blind adults read Braille, or exact published wording from NFB/AFB primary source—document exact wording and URL so we never misquote!).
   - Verify WHO *World Report on Vision* (2019) / WHO Blindness Fact Sheet (`>=2.2B` impaired, `>=1B` unaddressed, `~$411B` productivity loss) and GBD 2020 VLEG (`PMC7820390`: `43.3M` blind global, `~11.9M` South Asia).
2. **All 22 Asia-Pacific Economies** (exact 22 required by `ORIGINAL_REQUEST.md` R3):
   `Bangladesh, India, Indonesia, Malaysia, Thailand, Vietnam, Sri Lanka, Pakistan, Nepal, Philippines, China, Hong Kong, Taiwan, Singapore, Brunei, Myanmar, Cambodia, Laos, Japan, South Korea, Australia, New Zealand`.
   For EVERY single one of the 22 economies, obtain and record with **exact source name + URL**:
   - Total population (World Bank / UN / official census, recent year noted)
   - Blindness & moderate-to-severe vision impairment (MSVI) prevalence (%) and estimated counts (IAPB Vision Atlas / VLEG GBD 2020 / WHO / national health survey—explicitly state year & scope e.g. "all-age" or "50+" per source!)
   - Official language(s) & primary **Braille script(s)** (UNESCO / ICEVI / Perkins *World Braille Usage* 3rd ed. 2013 or national Braille authority) + **BB1 `BrailleEntry` 6-bit firmware compatibility** (ready today / table extension required / multi-cell Grade-1 notes for CJK/Japanese/Korean)
   - **WIPO Marrakesh Treaty** status (ratified/acceded year or not yet party, cited from WIPO)
   - **National Mains Voltage / Plug / Grid Profile** + **BB1 Wiring Board v4 `JP1`/`J5` Power Adaptability** (`1-2 AA direct <=6.5V` or `2-3 S9V11F5 buck-boost 3-16V` with local NiMH/Li-ion/USB 5V)
   - **Target Local NGO / Ministry / School Partner** (real verified organization name + URL, e.g., BERDO & DU/Sightsavers in BD, NAB/Saksham in India, Pertuni in Indonesia, MAB in Malaysia, TAB in Thailand, VBA in Vietnam, etc.)
   - **APICTA Member Status & Entry Tier** (Tier 1 Priority / Tier 2 Scale / Tier 3 Localization)

Write `progress.md` (`Last visited:` UTC), `analysis.md`, `handoff.md`, and `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\research_22_countries.json`, then notify orchestrator `c7ac0ea3-7af9-4c71-8786-289d601f703f` via `send_message`.
