"""Master E2E runner orchestrating all 5 BrailleBridge APICTA verification modules."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from common import DEFAULT_DOWNLOADS_DIR, DEFAULT_PKG_DIR
from verify_deck import verify_deck
from verify_package_and_citations import verify_package_and_citations
from verify_qa import verify_qa
from verify_script import verify_script
from verify_xlsx import verify_xlsx


def run_all(
    pkg_dir: Path,
    downloads_dir: Path,
    png_dir: Path,
    skip_downloads: bool = False,
) -> dict[str, Any]:
    pptx_path = pkg_dir / "01_Presentation_Deck" / "BrailleBridge_APICTA_Deck.pptx"
    pdf_path = pkg_dir / "01_Presentation_Deck" / "BrailleBridge_APICTA_Deck.pdf"
    html_path = pkg_dir / "01_Presentation_Deck" / "BrailleBridge_APICTA_Deck.html"
    asset_dir = pkg_dir / "_build" / "assets"

    deck_res = verify_deck(pptx_path, pdf_path, html_path, png_dir, asset_dir=asset_dir)

    script_res = verify_script(
        pkg_dir / "02_Pitch_Script_and_Demo" / "BrailleBridge_APICTA_Pitch_Script_and_Demo.docx",
        pkg_dir / "02_Pitch_Script_and_Demo" / "BrailleBridge_APICTA_Pitch_Script_and_Demo.pdf",
    )

    xlsx_res = verify_xlsx(
        pkg_dir / "03_AsiaPacific_Expansion" / "BrailleBridge_22_Country_AsiaPacific_Expansion.xlsx",
        pkg_dir / "03_AsiaPacific_Expansion" / "BrailleBridge_22_Country_AsiaPacific_Expansion.docx",
        pkg_dir / "03_AsiaPacific_Expansion" / "BrailleBridge_22_Country_AsiaPacific_Expansion.pdf",
    )

    app_count = max(6, int(deck_res.get("pptx", {}).get("appendix_slides") or 7))
    qa_res = verify_qa(
        pkg_dir / "04_Judge_QA_CheatSheet" / "BrailleBridge_Top20_APICTA_Judge_QA.docx",
        pkg_dir / "04_Judge_QA_CheatSheet" / "BrailleBridge_Top20_APICTA_Judge_QA.pdf",
        max_appendix_count=app_count,
    )

    pkg_res = verify_package_and_citations(pkg_dir, downloads_dir, skip_downloads=skip_downloads)

    results = [deck_res, script_res, xlsx_res, qa_res, pkg_res]
    overall_ok = all(r["ok"] for r in results)
    return {
        "overall_ok": overall_ok,
        "summary": {r["check"]: {"ok": r["ok"], "error_count": len(r.get("errors", []))} for r in results},
        "results": results,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run all BrailleBridge APICTA E2E verification checks.")
    parser.add_argument("--pkg-dir", type=Path, default=DEFAULT_PKG_DIR)
    parser.add_argument("--downloads-dir", type=Path, default=DEFAULT_DOWNLOADS_DIR)
    parser.add_argument("--png-dir", type=Path, default=None)
    parser.add_argument("--skip-downloads", action="store_true")
    parser.add_argument("--json-out", type=Path, default=None)
    parser.add_argument("--json", action="store_true", help="Print JSON only")
    args = parser.parse_args(argv)

    png_dir = args.png_dir or (args.pkg_dir / "_build" / "e2e_slide_pngs")
    report = run_all(args.pkg_dir, args.downloads_dir, png_dir, skip_downloads=args.skip_downloads)

    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(json.dumps(report, indent=2), encoding="utf-8")

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print("=== BrailleBridge APICTA E2E Verification Summary ===")
        for name, info in report["summary"].items():
            status = "PASS" if info["ok"] else "FAIL"
            print(f"  [{status}] {name} (errors={info['error_count']})")
        print(f"OVERALL: {'PASS' if report['overall_ok'] else 'FAIL'}")
        if not report["overall_ok"]:
            print("\n--- Failure Details ---")
            for r in report["results"]:
                for err in r.get("errors", []):
                    print(f"  [{r['check']}] {err}")
    return 0 if report["overall_ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
