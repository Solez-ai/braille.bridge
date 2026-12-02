import csv
import json
import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"c:\Projects\braile_bridge")
INO_PATH = ROOT / "braile" / "braile.ino"
PINS_CSV_PATH = ROOT / "hardware" / "bb1_wiring_board_v4" / "exports" / "bb1_wiring_board_v4_pins.csv"
RELAY_PATH = ROOT / "braille-desktop" / "relay.py"
OUT_JSON = ROOT / "APICTA_Championship_Package" / "_build" / "canonical_specs.json"


def parse_firmware_and_hamming():
    text = INO_PATH.read_text(encoding="utf-8")

    # GPIO defines
    gpio = {}
    for m in re.finditer(r"^#define\s+(DOT_[1-6]|SPACE|SHIFT)\s+(\d+)", text, re.MULTILINE):
        gpio[m.group(1)] = int(m.group(2))

    # Timing constants
    timing = {}
    for const_name in [
        "DEFAULT_DEBOUNCE_MS",
        "DEFAULT_WINDOW_MS",
        "CHORD_HOLD_MAX_MS",
        "SHIFT_TAP_MAX_MS",
        "SHIFT_TAP_MIN_MS",
        "SHIFT_BKSP_COOLDOWN_MS",
    ]:
        m = re.search(rf"{const_name}\s*=\s*(\d+)", text)
        if m:
            timing[const_name] = int(m.group(1))

    # Parse brailleDict[]
    dict_block_m = re.search(r"const\s+BrailleEntry\s+brailleDict\[\]\s*=\s*\{(.*?)\n\};", text, re.DOTALL)
    if not dict_block_m:
        raise RuntimeError("Could not locate brailleDict[] in braile.ino")
    dict_block = dict_block_m.group(1)

    entry_re = re.compile(
        r'\{\s*0b([01]{6})\s*,\s*(nullptr|"[^"]*")\s*,\s*(nullptr|"[^"]*")\s*\}'
    )
    entries = []
    english_chords = {}
    bangla_entries = []
    for m in entry_re.finditer(dict_block):
        bits_str = m.group(1)
        chord_val = int(bits_str, 2)
        eng_raw = m.group(2)
        bn_raw = m.group(3)
        eng = None if eng_raw == "nullptr" else eng_raw.strip('"')
        bn = None if bn_raw == "nullptr" else bn_raw.strip('"')
        entries.append({"chord_bin": f"0b{bits_str}", "chord_int": chord_val, "english": eng, "bangla": bn})
        if eng is not None and len(eng) == 1 and "a" <= eng <= "z":
            english_chords[eng] = chord_val
        if bn is not None:
            bangla_entries.append({"chord_bin": f"0b{bits_str}", "bangla": bn})

    if len(english_chords) != 26:
        raise RuntimeError(f"Expected 26 English letters, got {len(english_chords)}")

    # Compute exact 6-bit Hamming-distance-1 pairs across the 26 English letters
    letters = sorted(english_chords.keys())
    neighbors = {ch: [] for ch in letters}
    dist1_pairs = []
    for i, a in enumerate(letters):
        for b in letters[i + 1 :]:
            xor = english_chords[a] ^ english_chords[b]
            if bin(xor).count("1") == 1:
                diff_bit = xor.bit_length()  # 1-based dot index (dot 1 = bit 0 -> bit_length 1)
                dist1_pairs.append({
                    "pair": f"{a}-{b}",
                    "a": a,
                    "b": b,
                    "a_bin": f"0b{english_chords[a]:06b}",
                    "b_bin": f"0b{english_chords[b]:06b}",
                    "differing_dot": diff_bit,
                })
                neighbors[a].append(b)
                neighbors[b].append(a)

    neighbor_counts = {ch: len(neighbors[ch]) for ch in letters}
    max_deg = max(neighbor_counts.values())
    min_deg = min(neighbor_counts.values())
    max_letters = sorted([ch for ch, deg in neighbor_counts.items() if deg == max_deg])
    min_letters = sorted([ch for ch, deg in neighbor_counts.items() if deg == min_deg])

    # Parse shiftSymbols and banglaShiftMap counts
    shift_sym_m = re.search(r"const\s+ShiftSymbol\s+shiftSymbols\[\]\s*=\s*\{(.*?)\n\};", text, re.DOTALL)
    shift_syms = re.findall(r'\{\s*0b[01]{6}\s*,\s*"([^"]+)"\s*\}', shift_sym_m.group(1)) if shift_sym_m else []

    bn_shift_m = re.search(r"const\s+BanglaShiftEntry\s+banglaShiftMap\[\]\s*=\s*\{(.*?)\n\};", text, re.DOTALL)
    bn_kars = []
    if bn_shift_m:
        for km in re.finditer(r'\{\s*0b[01]{6}\s*,\s*(nullptr|"[^"]*")\s*\}', bn_shift_m.group(1)):
            if km.group(1) != "nullptr":
                bn_kars.append(km.group(1).strip('"'))

    return {
        "source_file": str(INO_PATH),
        "gpio_mapping": gpio,
        "timing_ms": timing,
        "timing_summary": {
            "mode": "decode-on-release",
            "debounce_ms": timing["DEFAULT_DEBOUNCE_MS"],
            "debounce_tunable_range_ms": [5, 50],
            "default_window_ms": timing["DEFAULT_WINDOW_MS"],
            "window_tunable_range_ms": [50, 300],
            "peak_wpm": "100+",
            "sustained_wpm_range": "40-70",
            "stuck_key_safety_ms": timing["CHORD_HOLD_MAX_MS"],
            "lang_toggle_chord": "0b111000 (Dots 4+5+6 held 500 ms)",
            "capital_sign": "0b100000 (Dot 6 once=CAPS_ONCE, twice=CAPS_LOCK)",
            "shift_tap_backspace_ms": [timing["SHIFT_TAP_MIN_MS"], timing["SHIFT_TAP_MAX_MS"]],
        },
        "dictionary_counts": {
            "brailleDict_total_entries": len(entries),
            "english_grade1_letters": len(english_chords),
            "bangla_bharati_entries": len(bangla_entries),
            "shift_digits": 10,
            "shift_math_punctuation_count": len(shift_syms),
            "shift_math_punctuation_symbols": shift_syms,
            "bangla_dependent_vowel_kars": len(bn_kars),
            "addressable_6bit_nonempty_chords": 63,
            "layers_exposed": 4,
            "max_addressable_outputs": 252,
        },
        "hamming_analysis_english_6bit": {
            "total_letters": len(english_chords),
            "total_letter_pairs": len(letters) * (len(letters) - 1) // 2,
            "hamming_distance_1_pair_count": len(dist1_pairs),
            "max_neighbors_count": max_deg,
            "max_neighbors_letters": max_letters,
            "min_neighbors_count": min_deg,
            "min_neighbors_letters": min_letters,
            "neighbor_counts_by_letter": neighbor_counts,
            "neighbors_by_letter": neighbors,
            "distance_1_pairs": dist1_pairs,
        },
    }


def parse_pcb_csv():
    rows = list(csv.DictReader(PINS_CSV_PATH.open(encoding="utf-8")))
    total_pins = len(rows)
    connected = [r for r in rows if r["Net"] != "NC"]
    nc = [r for r in rows if r["Net"] == "NC"]
    nets = sorted({r["Net"] for r in connected})
    gnd_pins = [f"{r['Reference']}.{r['Pin']}" for r in rows if r["Net"] == "GND"]
    j5 = {r["Pin"]: {"function": r["Function"], "net": r["Net"]} for r in rows if r["Reference"] == "J5"}
    jp1 = {r["Pin"]: {"net": r["Net"]} for r in rows if r["Reference"] == "JP1"}
    j2_19 = next(r["Net"] for r in rows if r["Reference"] == "J2" and r["Pin"] == "19")
    return {
        "source_csv": str(PINS_CSV_PATH),
        "board_name": "BB1 Wiring Board v4",
        "dimensions_mm": [66.0, 52.0, 1.2],
        "corner_radius_mm": 1.5,
        "layers": 2,
        "surface_finish": "Lead-Free HASL",
        "copper_weight_oz": 1,
        "power_trace_width_mm": 1.00,
        "signal_trace_width_mm": 0.30,
        "total_pins_checked": total_pins,
        "connected_pins": len(connected),
        "nc_pins": len(nc),
        "active_nets_count": len(nets),
        "active_nets": nets,
        "gnd_pins_count": len(gnd_pins),
        "gnd_pins": gnd_pins,
        "total_vias": 31,
        "gnd_stitching_vias": 27,
        "signal_vias": 4,
        "erc_errors": 0,
        "erc_warnings": 0,
        "drc_violations": 0,
        "netlist_parity_mismatches": 0,
        "j2_pin19_net": j2_19,
        "j5_pinout": j5,
        "jp1_pinout": jp1,
        "power_modes": {
            "mode_a_1_2": "AA direct bypass (max 6.5V, J5 optional)",
            "mode_b_2_3": "Regulated 5V buck-boost via D2 + J5 Pololu S9V11F5 (3-16V max)",
            "no_shunt": "Battery isolated; center-common DIODE_IN prevents SW_BACK/V5_MOD short",
        },
        "jlcpcb_gerber_archive": "hardware/bb1_wiring_board_v4/bb1_wiring_board_v4_jlcpcb.zip",
    }


def parse_multi_esp32():
    text = RELAY_PATH.read_text(encoding="utf-8")
    matches = re.findall(r'\(\s*"(BrailleBridge \d+)"\s*,\s*"([0-9A-F:]{17})"\s*\)', text)
    return {
        "source_file": str(RELAY_PATH),
        "nus_service_uuid": "6E400001-B5A3-F393-E0A9-E50E24DCCA9E",
        "nus_tx_uuid": "6E400002-B5A3-F393-E0A9-E50E24DCCA9E",
        "nus_rx_uuid": "6E400003-B5A3-F393-E0A9-E50E24DCCA9E",
        "ble_hid_service_uuid": "0x1812",
        "mtu_bytes": 247,
        "usb_serial_baud": 115200,
        "verified_classroom_units": [
            {"name": name, "mac": mac} for name, mac in matches
        ] + [{"name": "BrailleBridge", "role": "Production BB1 input unit"}],
        "failover_architecture": "WinRT Bluetooth radio auto-enable + BLE GATT primary + automatic USB UART (CP210x/CH9102/CH340) failover at 115200 baud with dtr=False/rts=False",
        "desktop_exe": "braille-desktop/dist/BrailleBridge_v12.exe",
        "tts_booster_range_pct": [100, 300],
        "android_translate_languages_approx": 128,
    }


def build_specs():
    fw = parse_firmware_and_hamming()
    pcb = parse_pcb_csv()
    multi = parse_multi_esp32()

    specs = {
        "schema_version": "1.0.0",
        "brand": {
            "name": "BrailleBridge",
            "mark": "b°bridge",
            "creator": "Samin Yeasar",
            "org": "Solez-ai",
            "website": "https://solez.vercel.app/",
            "docs_url": "https://braille.mintlify.site/",
            "license_reconciled": "Apache 2.0",
            "colors": {
                "midnight_navy": "#001242",
                "deep_navy": "#000B29",
                "mid_navy": "#0A2463",
                "ice_blue": "#AFC4FA",
                "navy_tint": "#EDF1FA",
                "warm_cream": "#FAF6F0",
                "cream_deep": "#F3ECE1",
                "paper_white": "#FFFDF9",
                "bridge_orange": "#FF7315",
                "jet_ink": "#111111",
                "slate_muted": "#64748B",
            },
            "fonts": {
                "serif": "Noto Serif",
                "sans": "Poppins",
                "body": "Garet",
                "bangla": "Noto Sans Bengali",
            },
        },
        "bb1_hardware": {
            "enclosure_mm": {"length": 180, "width": 80, "front_height": 30, "back_height": 40, "tilt_deg": 7.1},
            "switches": "8 x Outemu Red linear mechanical switches (6 dots + Space + Shift)",
            "bom_parts_usd": 11.70,
            "bom_parts_rounded_usd": 12.00,
            "bom_breakdown_usd": {
                "esp32_devkit_38pin": 5.00,
                "outemu_red_x8": 3.00,
                "keycaps_3d_printed_x8": 1.00,
                "perfboard_or_pcb": 0.80,
                "pla_filament_30g": 1.20,
                "m3_screws_wire_solder": 0.70,
            },
            "landed_production_cost_usd": 15.00,
            "firmware": fw,
            "pcb_v4": pcb,
            "multi_esp32": multi,
        },
        "competitor_benchmarks": {
            "devices": [
                {"name": "BrailleBridge 1 (Parts BOM)", "price_usd": 12, "note": "$11.70 exact BOM; $15 landed"},
                {"name": "BrailleBridge 1 (List)", "price_usd": 30, "note": "Standalone; 0 student phone needed"},
                {"name": "Orbit Writer", "price_usd": 149, "note": "Requires student phone/host"},
                {"name": "Orbit Reader 20", "price_usd": 799, "note": "20-cell single-line"},
                {"name": "Perkins Classic Brailler", "price_usd": 810, "note": "4.8 kg mechanical paper; no live digital view"},
                {"name": "Perkins SMART Brailler", "price_usd": 1895, "note": "Single-student screen; no multi-student console; no Bengali"},
                {"name": "Mantis Q40", "price_usd": 1995, "note": "APH price ($2,682-$2,699 retail)"},
                {"name": "40-Cell Piezo Displays", "price_range_usd": [4000, 6000], "note": "$100-$150/cell"},
            ],
            "class_of_30_exam_hall_usd": {
                "bb1_parts_30": 360,
                "bb1_list_30": 900,
                "bb1_school_pack_25_plus_5": 825,
                "orbit_writer_30_excl_phones": 4470,
                "perkins_classic_30": 24300,
                "perkins_smart_30": 56850,
                "perkins_smart_reconciliation_note": "30 x $1,895 = $56,850 (corrects $44,850 typo in Comparison.docx line 131)",
            },
        },
        "buy_to_give_financials": {
            "source_doc": r"C:\Users\Samin Yeasar\Downloads\BrailleBridge_Business_Model.docx",
            "unit_economics": {
                "list_price_usd": 30.00,
                "avg_realized_price_usd": 28.50,
                "landed_cost_usd": 15.00,
                "gross_surplus_at_list_usd": 15.00,
                "impact_fund_share_of_surplus_pct": 70,
                "impact_fund_at_list_usd": 10.50,
                "team_share_of_surplus_pct": 30,
                "team_share_at_list_usd": 4.50,
                "free_rural_unit_full_cost_usd": 20.00,
                "free_units_per_paid_unit_at_list": 0.525,
            },
            "packages": [
                {"name": "Single Device", "units": 1, "price_usd": 30.00, "free_funded": 0.5},
                {"name": "Starter Pack", "units": 5, "price_usd": 150.00, "free_funded": 2.6},
                {"name": "Classroom Pack (5% disc)", "units": 10, "price_usd": 285.00, "free_funded": 4.7},
                {"name": "School Pack (10% disc)", "units": 25, "price_usd": 675.00, "free_funded": 10.5},
                {"name": "Sponsor a Classroom (Donor)", "units": 10, "price_usd": 200.00, "team_margin_usd": 0.00, "free_funded": 10.0},
            ],
            "three_year_targets_at_28_50_avg": {
                "years": [
                    {"year": 1, "sold": 500, "revenue_usd": 14250, "prod_cost_usd": 7500, "surplus_usd": 6750, "impact_fund_usd": 4725, "team_share_usd": 2025, "free_units": 236},
                    {"year": 2, "sold": 2000, "revenue_usd": 57000, "prod_cost_usd": 30000, "surplus_usd": 27000, "impact_fund_usd": 18900, "team_share_usd": 8100, "free_units": 945},
                    {"year": 3, "sold": 5000, "revenue_usd": 142500, "prod_cost_usd": 75000, "surplus_usd": 67500, "impact_fund_usd": 47250, "team_share_usd": 20250, "free_units": 2362},
                ],
                "cumulative": {
                    "sold": 7500,
                    "revenue_usd": 213750,
                    "prod_cost_usd": 112500,
                    "surplus_usd": 101250,
                    "impact_fund_usd": 70875,
                    "team_share_usd": 30375,
                    "free_units": 3543,
                },
            },
        },
        "field_validation": {
            "logo_isolation_rule": "BERDO, Dhaka University, and Sightsavers logos ONLY on Slide 10 (and optional Appendix A7)",
            "berdo": {
                "name": "Blind Education and Rehabilitation Development Organization (BERDO)",
                "founded": "17 July 1991",
                "location": "Rupnagar, Mirpur, Dhaka, Bangladesh",
                "founder_executive_director": "Md. Saidul Huq",
                "founder_honors": ["2026 Independence Award (Swadhinata Puruskar)", "2023 Ekushey Padak", "Ashoka Fellow (1995)", "Rotary International (1994)", "World Bank McNamara Fellow (2001)"],
                "published_figures_note": "BERDO published organizational figures across reporting periods (not independently audited totals)",
                "published_figures": {"braille_books_students_reached_by_2025": 15118, "braille_books_2025": 1548, "people_trained": 2012, "jobs_supported": 400},
                "video_url": "https://youtu.be/4cl6KOXK6Is",
            },
            "dhaka_university_sightsavers": {
                "facility": "Resource Centre for the Visually Impaired Students, Dhaka University Central Library",
                "established": 2007,
                "joint_sponsors": ["Dhaka University Library", "Sightsavers"],
                "benchmark": "Side-by-side testing against mechanical Perkins Brailler with visually impaired students (English + Bharati Bangla)",
                "video_url": "https://youtu.be/cBVkKMnPTk8",
            },
        },
        "bb2_rd_roadmap": {
            "honest_stage": "Early-stage physical Mini V0 prototype built & bench-assembled; PC unit tests pass; quantitative bench endurance, Bangla, blind-reader trials, and 1x (40x25) miniaturization remain open R&D items.",
            "mini_v0": {
                "cells": "6x1",
                "passive_pins": 36,
                "actuators_total": 5,
                "actuator_breakdown": "3x SG90 row levers + 1x 28BYJ-48 stepper + 1x MG90S reset crank",
                "scale_factor": 3.6,
                "dot_pitch_mm": 9.0,
                "cell_pitch_mm": 26.0,
                "stroke_mm": 2.0,
                "enclosure_mm": [293, 113, 53],
                "control": "ESP32 Wi-Fi SoftAP (192.168.4.1), REST API, UEB Grade 1",
                "target_cost_bdt": [2000, 3000],
                "target_cost_usd_approx": [17, 25],
                "modelled_write_time_bridge_s": 33.0,
                "modelled_write_time_36dots_s": 43.1,
                "power_free_memory": True,
            },
            "tablet_concept_40x25": {
                "cells": "40x25 (1,000 cells / 6,000 dots)",
                "standard": "UKAAF B008 (2.5 mm dot pitch, 6.0 mm cell pitch, 10.0 mm line spacing)",
                "actuator_scaling_model": [
                    {"architecture": "Conventional 40x25 (1 per dot)", "actuators": 6000},
                    {"architecture": "BB2 25-head (1 head/line)", "actuators": 101, "modelled_page_min": 1.1},
                    {"architecture": "BB2 Comb-bar (1 pusher/line)", "actuators": 28, "modelled_page_min": 3.0},
                    {"architecture": "BB2 5-head", "actuators": 25, "modelled_page_min": 5.2},
                    {"architecture": "BB2 1-head / Mini V0", "actuators": 5, "modelled_page_min": 26.1},
                ],
                "status": "3D concept model only — NOT yet built at 2.5 mm scale",
            },
        },
    }

    OUT_JSON.write_text(json.dumps(specs, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Wrote {OUT_JSON}")
    print(f"  brailleDict entries: {fw['dictionary_counts']['brailleDict_total_entries']}")
    print(f"  English letters: {fw['dictionary_counts']['english_grade1_letters']}")
    print(f"  Bangla entries: {fw['dictionary_counts']['bangla_bharati_entries']}")
    print(f"  Hamming distance-1 pairs: {fw['hamming_analysis_english_6bit']['hamming_distance_1_pair_count']}")
    print(f"  Max neighbors ({fw['hamming_analysis_english_6bit']['max_neighbors_count']}): {fw['hamming_analysis_english_6bit']['max_neighbors_letters']}")
    print(f"  Min neighbors ({fw['hamming_analysis_english_6bit']['min_neighbors_count']}): {fw['hamming_analysis_english_6bit']['min_neighbors_letters']}")
    print(f"  PCB pins: {pcb['total_pins_checked']} (connected={pcb['connected_pins']}, nc={pcb['nc_pins']}, nets={pcb['active_nets_count']}, gnd={pcb['gnd_pins_count']})")


if __name__ == "__main__":
    build_specs()
