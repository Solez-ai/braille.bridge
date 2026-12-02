# Handoff Report — Spec Miner M1 (`spec_miner_m1_apac`)

## 1. Observation
- Read and recorded requirements from `c:\Projects\braile_bridge\.agents\teamwork\ORIGINAL_REQUEST.md` (lines 1-57), `c:\Projects\braile_bridge\PROJECT.md` (lines 1-70), and `c:\Projects\braile_bridge\.agents\teamwork\spec_miner_m1_apac\DISPATCH.md` (lines 1-30).
- Verified BB1 firmware struct & 6-bit chord mechanics in `c:\Projects\braile_bridge\braile\braile.ino` (lines 22-29, v2.1 `2026-11-20`: `struct BrailleEntry { uint8_t chord; const char* english; const char* bangla; };`, BLE HID for ASCII + BLE NUS & USB Serial 115200 baud for UTF-8) and PCB v4 specs from `PROJECT.md` (`66.0x52.0x1.2 mm`, `15` nets, `31` vias, `71` pins, `0` ERC/DRC errors, `JP1=[1-2 AA <=6.5V, 2-3 5V module 3-16V]`, `J5=[1:VIN,2:GND,3:VOUT,4:EN(NC)]`, `$30` list / `$28.50` avg / `$15` landed / `70%` Impact Fund).
- Retrieved and saved primary external datasets/citations:
  - WHO Fact Sheet (`2026-02-10`): `steps\21\content.md` (`>=2.2B`, `>=1B`, `US$ 411B`, `US$ 25B` WHO *World Report on Vision* 2019).
  - GBD 2020 VLEG `PMC7820390`: `steps\22\content.md` (`43.3M` blind, `295M` MSVI, `258M` mild VI, `510M` presbyopia, 2050 `61.0M`/`474M`) + South Asia paper `Ophthalmic Epidemiology` `PMID:39637401` (`11.94M` blind, `96.22M` MSVI).
  - US Braille Literacy citations: NFB (2009) `braille_literacy_report_web.pdf`, Ruby Ryles (1996, *JVIB* 90(3):219-226), and Toussaint & Tiger (2010, `PMC2884344`, `steps\207\content.md`).
  - Bangladesh local surveys: *BMJ Open* 2022 (`PMC8977819`, `steps\149\content.md`: `1.0%` blindness, `12.1%` low vision among `>=40`) and *The Business Standard* (`2025-04-23`, `steps\152\content.md`: BBS 2021 `60%` unenrolled / `65%` primary / `35%` secondary, `3x` Braille textbook cost, 1994 Braille freeze).
  - World Bank Open Data API (`SP.POP.TOTL` in `steps\103\content.md`, `EG.ELC.ACCS.RU.ZS` in `steps\131\content.md`, `lastupdated: 2026-11-11`).
  - IAPB Vision Atlas Knack API (`object_id=37` in `steps\123\content.md`, cross-checked against `object_id=38` in `steps\138\content.md` and `https://visionatlas.iapb.org/country-data/bangladesh/` in `steps\139\content.md`).
  - Official APICTA Member Economies (`https://apicta.org/member-economies/`, `steps\44\content.md`: 15 economies), WIPO Marrakesh Treaty (`https://www.wipo.int/treaties/en/ip/marrakesh/summary_marrakesh.html`, `steps\200\content.md`), Perkins *World Braille Usage* 3rd ed. (`https://www.perkins.org/resource/world-braille-usage/`, `steps\166\content.md`), WorldStandards mains/plugs (`https://www.worldstandards.eu/electricity/plug-voltage-by-country/`, `steps\179\content.md`), HK C&SD Report No. 63 (`steps\193\content.md`), Taiwan MOI (`steps\216\content.md`), and live HTTP-200 partner URLs (`steps\194,195,214,222-241,251-257`).
- Authored `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\research_22_countries.json` and validated 100% numeric & schema parity via Python against the raw saved API JSON captures (`exit code 0`: `ALL 22 COUNTRIES & AGGREGATES VERIFIED 100% AGAINST RAW API FILES!`).

## 2. Logic Chain
1. Cross-matching `object_id=37` (`Chart_37`) values for Bangladesh against `object_id=38` (`Year=2020`) proved `object_id=37` represents GBD 2019/VLEG year-2020 all-age estimates (`948,295` blind, `7,478,869` MSVI), giving consistent year/scope across 21 of 22 economies.
2. Because IAPB omits Hong Kong and World Bank omits Taiwan, sourcing Hong Kong vision loss from HKSAR C&SD Special Topics Report No. 63 (`47,600`, `0.6%` seeing difficulty) and Taiwan population from MOI Household Registration (`23,299,132` Dec 2025 / `23,400,220` Dec 2024) closed both statistical gaps with primary government sources without interpolation.
3. Testing live partner URLs revealed three stale/unreachable domains (`cambodianblindassociation.org`, `www.nichimou.org`, `www.kbuwel.or.kr`), which were replaced with live-verified alternatives (`wbu.ngo/member/association-of-the-blind-in-cambodia/`, `www.lighthouse.or.jp/`, `www.kbll.or.kr/`).
4. Mapping UNESCO/Perkins Braille scripts onto BB1's 6-bit `BrailleEntry` + BLE NUS UTF-8 channel and mapping World Bank `EG.ELC.ACCS.RU.ZS` + WorldStandards voltages onto PCB v4's `JP1`/`J5` wide-input architecture establishes direct engineering evidence for Tier 1 (`5` markets), Tier 2 (`8` markets), and Tier 3 (`9` markets) expansion.

## 3. Caveats
- Hong Kong C&SD Report No. 63 measures functional seeing difficulty (`47,600`, `0.6%`) rather than GBD-separated Blindness vs. MSVI; `blindness_count` and `msvi_count` are therefore left explicitly `null` in `research_22_countries.json` with `combined_blindness_plus_msvi_count = 47600` documented cleanly.
- Taiwan is not a UN/WIPO member and thus not a party to the WIPO Marrakesh Treaty; domestic print-disability exceptions apply under Taiwan Copyright Act Article 53 (`tipo.gov.tw`). Taiwan also lacks a World Bank rural electrification series (`100%` national universal grid noted).
- Singapore is absent from the `apicta.org/member-economies/` directory as of Nov 2026 (`15` listed economies) despite historical founding membership via SiTF/SGTech; `member_economy` is set strictly to `false` matching the live APICTA page, with the historical context recorded in `member_org`.
- Direct HTTP scraper requests to `nfb.org` and `iec.ch` return HTTP 403; NFB 2009 figures were cross-verified via `search_web` results plus peer-reviewed `PMC2884344` (Toussaint & Tiger, 2010), and mains/plug specs were verified via `worldstandards.eu`.

## 4. Conclusion
Task complete (Hard Handoff). All Slide 2 problem/literacy primary citations and all 22 Asia-Pacific economies required by `ORIGINAL_REQUEST.md` R3 have been researched from primary/authoritative live sources, reconciled against `PROJECT.md` BB1/PCB v4 specifications, written to `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\research_22_countries.json`, and programmatically verified (`exit code 0`) with zero fabricated metrics, zero blank fields, and zero redirect URLs.

## 5. Verification Method
Inspect `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\research_22_countries.json` and run an independent Python validation check against the JSON schema and API sources:
- Command: `python -c "import json; d=json.load(open(r'c:\Projects\braile_bridge\APICTA_Championship_Package\_build\research_22_countries.json', encoding='utf-8')); print(len(d['countries']), d['metadata']['apac_aggregate_summary'])"`
- Expected output: `22 {'economies_count': 22, 'total_population_2025': 4290373144, 'iapb_2020_blindness_21_economies': 27472641, 'iapb_2020_msvi_21_economies': 183362839, 'combined_blindness_plus_msvi_plus_hk_seeing_difficulty': 210883080, 'apicta_current_member_economies_count': 15, 'marrakesh_active_parties_or_extended_count': 16}`
- Invalidation condition: Fails if `countries` count != `22`, any string contains `vertexaisearch`, or any required field is empty/missing.
