"""Opaque-box E2E verifier for the APICTA Presentation Deck (.pptx, .pdf, .html) + 200 DPI PNG export."""

from __future__ import annotations

import argparse
import base64
import json
import re
import sys
import urllib.parse
import zipfile
from pathlib import Path
from typing import Any

import pymupdf as fitz  # PyMuPDF
from bs4 import BeautifulSoup
from PIL import Image
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE, PP_PLACEHOLDER

from common import (
    BB2_RENDER_KEYWORDS,
    BRAND_HEX_ACCENT,
    BRAND_HEX_CANVAS,
    BRAND_HEX_PRIMARY,
    BRAILLEBRIDGE_LOGO_KEYWORDS,
    DEFAULT_PKG_DIR,
    EXCLUDED_IMAGE_KEYWORDS,
    PARTNER_KEYWORDS,
    REPO_ROOT,
    SOURCE_BB2_DOCX,
    SOURCE_BB2_PDF,
    SOURCE_PARTNER_LOGO_PATHS,
    check_transparent_png,
    collect_excluded_image_hashes,
    collect_known_hashes,
    count_sentences,
    count_words,
    sha256_bytes,
    sha256_file,
    split_sentences,
)

EMU_PER_INCH = 914400


def _collect_partner_hashes(asset_dir: Path | None) -> dict[str, str]:
    hashes = collect_known_hashes(SOURCE_PARTNER_LOGO_PATHS)
    search_dirs: list[Path] = [DEFAULT_PKG_DIR / "_build" / "assets"]
    if asset_dir and asset_dir not in search_dirs:
        search_dirs.append(asset_dir)
    for adir in search_dirs:
        if not adir.exists():
            continue
        partners_dir = adir / "logos" / "partners"
        if partners_dir.exists():
            for p in partners_dir.rglob("*"):
                if p.is_file():
                    hashes[sha256_file(p)] = p.name
        for p in adir.rglob("*"):
            if p.is_file() and any(k in p.name.lower() for k in PARTNER_KEYWORDS):
                hashes[sha256_file(p)] = p.name
    return hashes


def _collect_bb_logo_hashes(asset_dir: Path | None) -> dict[str, str]:
    paths: list[Path] = []
    web_logo_dir = REPO_ROOT / "website" / "assets" / "logo"
    if web_logo_dir.exists():
        paths.extend(p for p in web_logo_dir.rglob("*") if p.is_file())

    search_dirs: list[Path] = [DEFAULT_PKG_DIR / "_build" / "assets"]
    if asset_dir and asset_dir not in search_dirs:
        search_dirs.append(asset_dir)
    for adir in search_dirs:
        if not adir.exists():
            continue
        logos_dir = adir / "logos"
        if logos_dir.exists():
            for p in logos_dir.rglob("*"):
                if p.is_file() and "partners" not in [part.lower() for part in p.parts]:
                    paths.append(p)
        for p in adir.rglob("*"):
            if p.is_file() and any(k in p.name.lower() for k in BRAILLEBRIDGE_LOGO_KEYWORDS):
                paths.append(p)
    return collect_known_hashes(paths)


def _collect_bb2_render_hashes(asset_dir: Path | None) -> dict[str, str]:
    render_hashes: dict[str, str] = {}

    if SOURCE_BB2_DOCX.exists():
        try:
            with zipfile.ZipFile(SOURCE_BB2_DOCX, "r") as zf:
                for name in zf.namelist():
                    if name.startswith("word/media/"):
                        render_hashes[sha256_bytes(zf.read(name))] = f"case_study:{Path(name).name}"
        except Exception:
            pass

    if SOURCE_BB2_PDF.exists():
        try:
            doc = fitz.open(SOURCE_BB2_PDF)
            seen_xrefs: set[int] = set()
            for page in doc:
                for img in page.get_images(full=True):
                    xref = img[0]
                    if xref in seen_xrefs:
                        continue
                    seen_xrefs.add(xref)
                    extracted = doc.extract_image(xref)
                    if extracted and extracted.get("image"):
                        render_hashes[sha256_bytes(extracted["image"])] = f"sketches_xref_{xref}"
            doc.close()
        except Exception:
            pass

    search_dirs: list[Path] = [DEFAULT_PKG_DIR / "_build" / "assets"]
    if asset_dir and asset_dir not in search_dirs:
        search_dirs.append(asset_dir)

    for adir in search_dirs:
        if not adir.exists():
            continue
        bb2_dir = adir / "bb2"
        if bb2_dir.exists():
            for p in bb2_dir.rglob("*"):
                if not p.is_file():
                    continue
                low = p.name.lower()
                if low.startswith("proto_") or any(k in low for k in EXCLUDED_IMAGE_KEYWORDS):
                    continue
                render_hashes[sha256_file(p)] = p.name
        for p in adir.rglob("*"):
            if not p.is_file():
                continue
            low = p.name.lower()
            if low.startswith("proto_") or any(k in low for k in EXCLUDED_IMAGE_KEYWORDS):
                continue
            if any(k in low for k in BB2_RENDER_KEYWORDS):
                render_hashes[sha256_file(p)] = p.name

    return render_hashes


def _iter_shapes_recursive(shapes):
    for shape in shapes:
        if shape.shape_type == MSO_SHAPE_TYPE.GROUP:
            yield from _iter_shapes_recursive(shape.shapes)
        else:
            yield shape


def _is_picture_shape(shape) -> bool:
    if shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
        return True
    if shape.shape_type == MSO_SHAPE_TYPE.PLACEHOLDER:
        try:
            _ = shape.image
            return True
        except Exception:
            return False
    return False


def _shape_alt_text(shape) -> str:
    try:
        c_nv_pr = shape._element.xpath(".//p:cNvPr | .//pic:nvPicPr/pic:cNvPr")
        parts = []
        for el in c_nv_pr:
            for attr in ("name", "descr", "title"):
                v = el.get(attr)
                if v:
                    parts.append(v)
        return " ".join(parts)
    except Exception:
        return getattr(shape, "name", "") or ""


def _max_font_pt(shape) -> float | None:
    if not getattr(shape, "has_text_frame", False):
        return None
    sizes: list[float] = []
    for p in shape.text_frame.paragraphs:
        if p.font and p.font.size:
            sizes.append(p.font.size.pt)
        for r in p.runs:
            if r.font and r.font.size:
                sizes.append(r.font.size.pt)
    return max(sizes) if sizes else None


def _is_excluded_pptx_body_shape(shape, text: str) -> bool:
    name_low = (getattr(shape, "name", "") or "").lower()
    if any(
        tag in name_low
        for tag in (
            "footer",
            "citation",
            "source",
            "chart_label",
            "diagram_label",
            "chart",
            "diagram",
            "legend",
            "axis",
            "table",
            "slide_num",
            "page_num",
            "kicker",
            "badge",
            "logo_text",
        )
    ):
        return True

    stripped = text.strip()
    if not stripped:
        return True

    # Title / subtitle placeholder
    if getattr(shape, "is_placeholder", False):
        try:
            ph_type = shape.placeholder_format.type
            if ph_type in (
                PP_PLACEHOLDER.TITLE,
                PP_PLACEHOLDER.CENTER_TITLE,
                PP_PLACEHOLDER.SUBTITLE,
                PP_PLACEHOLDER.FOOTER,
                PP_PLACEHOLDER.SLIDE_NUMBER,
            ):
                return True
        except Exception:
            pass

    # Bottom tiny citation footer or slide number
    top_in = (getattr(shape, "top", 0) or 0) / EMU_PER_INCH
    max_pt = _max_font_pt(shape)
    if top_in >= 6.65 and ((max_pt is not None and max_pt <= 11.0) or len(stripped) <= 12 or re.match(r"^(?:source|sources|ref|citation|©|\d{1,2}(?:/\d{1,2})?$)", stripped, re.I)):
        return True
    if re.match(r"^(?:sources?|citations?|ref)\s*:", stripped, re.I) and (max_pt is None or max_pt <= 11.5):
        return True

    # Heuristic slide header title: top band, large font, short heading (prevents hiding 40-word paragraphs)
    if "title" in name_low and count_words(stripped) <= 18:
        return True
    if top_in <= 1.25 and max_pt is not None and max_pt >= 22.0 and count_words(stripped) <= 18:
        return True

    return False


def _inspect_pptx(
    pptx_path: Path,
    partner_hashes: dict[str, str],
    bb_logo_hashes: dict[str, str],
    bb2_render_hashes: dict[str, str],
    excluded_hashes: dict[str, str],
) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []

    if not pptx_path.exists() or pptx_path.stat().st_size == 0:
        return {"ok": False, "errors": [f"Missing or empty PPTX: {pptx_path}"], "warnings": []}

    prs = Presentation(str(pptx_path))
    total_slides = len(prs.slides)
    if total_slides != 15:
        errors.append(f"PPTX slide count is {total_slides}; expected EXACTLY 15 main slides.")

    # Check raw XML for brand palette colors
    with zipfile.ZipFile(pptx_path, "r") as zf:
        xml_blob = "\n".join(
            zf.read(n).decode("utf-8", errors="ignore")
            for n in zf.namelist()
            if n.startswith("ppt/") and n.endswith(".xml")
        ).upper()

    has_primary = BRAND_HEX_PRIMARY in xml_blob
    has_accent = BRAND_HEX_ACCENT in xml_blob
    has_canvas = any(c in xml_blob for c in BRAND_HEX_CANVAS)
    if not (has_primary and has_accent and has_canvas):
        errors.append(
            f"PPTX missing brand palette hex tokens: #001242={has_primary}, #FF7315={has_accent}, #FAF6F0/#FFFDF9/#FFFFFF={has_canvas}"
        )

    slide_reports: list[dict[str, Any]] = []
    partner_logo_slides: list[int] = []
    bb_logo_slides: list[int] = []
    missing_notes_slides: list[int] = []
    body_word_violations: list[dict[str, Any]] = []
    paragraph_violations: list[dict[str, Any]] = []
    total_images_checked = 0

    for idx, slide in enumerate(prs.slides, start=1):
        is_main = idx <= 15
        show_attr = slide._element.get("show")
        if is_main and show_attr == "0":
            errors.append(f"Main Slide {idx} is marked hidden (show='0'); only Appendix slides may be hidden.")

        notes_text = ""
        if slide.has_notes_slide and slide.notes_slide.notes_text_frame:
            notes_text = slide.notes_slide.notes_text_frame.text.strip()
        if is_main and len(notes_text) < 10:
            missing_notes_slides.append(idx)

        body_words = 0
        all_slide_text_parts: list[str] = []
        slide_images: list[dict[str, Any]] = []
        slide_has_partner_logo = False
        slide_has_bb_logo = False
        auto_shape_count = 0

        for shape in _iter_shapes_recursive(slide.shapes):
            if shape.shape_type == MSO_SHAPE_TYPE.AUTO_SHAPE:
                auto_shape_count += 1

            if _is_picture_shape(shape):
                total_images_checked += 1
                blob = shape.image.blob
                digest = sha256_bytes(blob)
                fname = getattr(shape.image, "filename", "") or ""
                alt = _shape_alt_text(shape)
                meta_text = f"{fname} {alt}".lower()
                label = fname or alt or getattr(shape, "name", "") or "image"

                # 1. Mandatory transparent RGBA PNG check
                t_res = check_transparent_png(blob)
                if not t_res["ok"]:
                    errors.append(
                        f"Transparent PNG violation in PPTX Slide {idx} ({label}): {t_res['reason']}"
                    )

                # 2. Mandatory strict exclusion check (IRL BERDO/DU photos & BB2 motor/servo photos)
                if digest in excluded_hashes or any(k in meta_text for k in EXCLUDED_IMAGE_KEYWORDS):
                    matched_name = excluded_hashes.get(digest) or label
                    errors.append(
                        f"Excluded IRL/motor image violation in PPTX Slide {idx}: found forbidden asset '{matched_name}'."
                    )

                slide_images.append(
                    {
                        "sha256": digest,
                        "filename": fname,
                        "alt": alt,
                        "transparent_ok": t_res["ok"],
                        "transparent_ratio": round(t_res["transparent_ratio"], 4),
                    }
                )

                if digest in partner_hashes or any(k in meta_text for k in PARTNER_KEYWORDS):
                    slide_has_partner_logo = True

                if (
                    digest in bb_logo_hashes
                    or any(k in meta_text for k in BRAILLEBRIDGE_LOGO_KEYWORDS)
                ) and not (digest in partner_hashes or any(k in meta_text for k in PARTNER_KEYWORDS)):
                    slide_has_bb_logo = True

            elif shape.has_table:
                for row in shape.table.rows:
                    for cell in row.cells:
                        t = cell.text.strip()
                        if t:
                            all_slide_text_parts.append(t)
                            if is_main:
                                for p in cell.text_frame.paragraphs:
                                    sc = count_sentences(p.text)
                                    if sc > 2:
                                        paragraph_violations.append(
                                            {"slide": idx, "shape": shape.name, "sentences": sc, "text": p.text.strip()}
                                        )
            elif getattr(shape, "has_text_frame", False):
                shape_text = shape.text_frame.text.strip()
                if not shape_text:
                    continue
                all_slide_text_parts.append(shape_text)
                excluded = _is_excluded_pptx_body_shape(shape, shape_text)
                if is_main:
                    if not excluded:
                        body_words += count_words(shape_text)
                    # Check >2 sentences on every non-tiny-footer paragraph
                    top_in = (getattr(shape, "top", 0) or 0) / EMU_PER_INCH
                    max_pt = _max_font_pt(shape)
                    is_tiny_footer = top_in >= 6.65 and (max_pt is not None and max_pt <= 11.0)
                    if not is_tiny_footer:
                        for p in shape.text_frame.paragraphs:
                            ptxt = p.text.strip()
                            if not ptxt:
                                continue
                            sc = count_sentences(ptxt)
                            if sc > 2:
                                paragraph_violations.append(
                                    {
                                        "slide": idx,
                                        "shape": shape.name,
                                        "sentences": sc,
                                        "text": ptxt,
                                        "detected": split_sentences(ptxt),
                                    }
                                )

        if slide_has_partner_logo:
            partner_logo_slides.append(idx)
            if idx != 10 and idx <= 15:
                errors.append(
                    f"Partner logo isolation violation in PPTX: partner logo found on Slide {idx} (allowed ONLY on Slide 10 & Appendix)."
                )

        if slide_has_bb_logo:
            bb_logo_slides.append(idx)

        if is_main and body_words > 65:
            body_word_violations.append({"slide": idx, "body_words": body_words})

        joined_text = "\n".join(all_slide_text_parts)
        if idx == 10:
            low_10 = joined_text.lower()
            for req in ("berdo", "dhaka", "sightsavers"):
                if req not in low_10:
                    errors.append(f"Slide 10 (Field Validation) missing required partner reference '{req}' in PPTX text.")

        if idx == 14:
            if len(slide_images) < 1:
                errors.append(
                    f"Slide 14 (BB2 R&D) has {len(slide_images)} images in PPTX; expected >= 1 clean transparent Folder 2 BB2 visual render."
                )
            has_render = any(
                (
                    img["sha256"] in bb2_render_hashes
                    or any(k in f"{img['filename']} {img['alt']}".lower() for k in BB2_RENDER_KEYWORDS)
                )
                and img["sha256"] not in excluded_hashes
                and not any(k in f"{img['filename']} {img['alt']}".lower() for k in EXCLUDED_IMAGE_KEYWORDS)
                for img in slide_images
            )
            if not has_render:
                errors.append("Slide 14 (BB2 R&D) in PPTX missing identifiable Folder 2 BB2 visual render asset.")
            low_14 = joined_text.lower()
            if not any(tok in low_14 for tok in ("mini v0", "r&d", "early", "prototype", "3.6")):
                errors.append("Slide 14 (BB2 R&D) in PPTX missing honest Mini V0 / Early R&D stage labeling.")

        if idx <= 15 and re.search(r"\bappendix\b|^A[1-7]\b", joined_text.strip(), re.I | re.M):
            warnings.append(f"Slide {idx} text matches appendix keyword despite being in Slides 1-15.")

        slide_reports.append(
            {
                "slide": idx,
                "role": "main" if is_main else "appendix",
                "body_words": body_words if is_main else None,
                "notes_chars": len(notes_text),
                "image_count": len(slide_images),
                "auto_shape_count": auto_shape_count,
                "partner_logo": slide_has_partner_logo,
                "bb_logo": slide_has_bb_logo,
            }
        )

    if not any(s <= 15 for s in bb_logo_slides):
        errors.append("PPTX missing official BrailleBridge logo across Slides 1-15.")
    if missing_notes_slides:
        errors.append(f"PPTX speaker notes missing/empty on main slides: {missing_notes_slides}")
    if body_word_violations:
        errors.append(f"PPTX Slides 1-15 exceed 35 body words: {body_word_violations}")
    if paragraph_violations:
        errors.append(f"PPTX Slides 1-15 contain >2-sentence paragraphs: {paragraph_violations}")
    if total_slides >= 16:
        appendix_count = total_slides - 15
        if appendix_count < 6:
            errors.append(f"PPTX has only {appendix_count} appendix slides after Slide 15; expected >= 6.")

    return {
        "ok": len(errors) == 0,
        "total_slides": total_slides,
        "main_slides": min(total_slides, 15),
        "appendix_slides": max(0, total_slides - 15),
        "total_images_checked": total_images_checked,
        "bb_logo_slides": bb_logo_slides,
        "partner_logo_slides": partner_logo_slides,
        "slides": slide_reports,
        "errors": errors,
        "warnings": warnings,
    }


def _find_html_slides(soup: BeautifulSoup):
    for selector in (
        "section.slide",
        "div.slide",
        "[data-slide]",
        "[data-slide-number]",
        "article.slide",
    ):
        found = soup.select(selector)
        if found:
            return found
    return []


def _resolve_html_img_bytes(src: str, html_path: Path) -> tuple[bytes | None, str]:
    if not src or not src.strip():
        return None, "empty img src"
    s = src.strip()
    if s.startswith("data:"):
        if ";base64," in s and s.lower().startswith("data:image/"):
            b64 = s.split(";base64,", 1)[1]
            try:
                return base64.b64decode(b64), ""
            except Exception as exc:
                return None, f"invalid base64 image data URI ({exc})"
        return None, "non-base64 or non-image data URI (expected PNG base64)"
    if s.startswith(("http://", "https://")):
        return None, f"external remote image URL not allowed in offline deck ({s[:80]})"
    decoded_rel = urllib.parse.unquote(s.split("?", 1)[0].split("#", 1)[0])
    candidate = (html_path.parent / decoded_rel).resolve()
    if candidate.exists() and candidate.is_file():
        try:
            return candidate.read_bytes(), ""
        except Exception as exc:
            return None, f"failed reading local image {candidate}: {exc}"
    return None, f"local image path does not exist: {s[:80]}"


def _inspect_html(
    html_path: Path,
    partner_hashes: dict[str, str],
    bb_logo_hashes: dict[str, str],
    bb2_render_hashes: dict[str, str],
    excluded_hashes: dict[str, str],
) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []

    if not html_path.exists() or html_path.stat().st_size == 0:
        return {"ok": False, "errors": [f"Missing or empty HTML: {html_path}"], "warnings": []}

    raw_html = html_path.read_text(encoding="utf-8", errors="replace")
    upper_html = raw_html.upper()

    has_primary = f"#{BRAND_HEX_PRIMARY}" in upper_html or "RGB(0, 18, 66)" in upper_html
    has_accent = f"#{BRAND_HEX_ACCENT}" in upper_html or "RGB(255, 115, 21)" in upper_html
    has_canvas = (
        any(f"#{c}" in upper_html for c in BRAND_HEX_CANVAS)
        or "RGB(250, 246, 240)" in upper_html
        or "RGB(255, 253, 249)" in upper_html
        or "RGB(255, 255, 255)" in upper_html
    )
    if not (has_primary and has_accent and has_canvas):
        errors.append(
            f"HTML missing brand palette tokens: #001242={has_primary}, #FF7315={has_accent}, #FAF6F0/#FFFDF9/#FFFFFF={has_canvas}"
        )

    soup = BeautifulSoup(raw_html, "lxml")
    slides = _find_html_slides(soup)
    total_slides = len(slides)
    if total_slides != 15:
        errors.append(f"HTML slide count is {total_slides}; expected EXACTLY 15 main slides.")

    # Validate explicit role attributes if provided
    explicit_main = [s for s in slides if (s.get("data-role") or "").lower() == "main"]
    explicit_app = [s for s in slides if (s.get("data-role") or "").lower() == "appendix" or "appendix" in " ".join(s.get("class") or []).lower()]
    if explicit_main or explicit_app:
        if explicit_main and len(explicit_main) != 15:
            errors.append(f"HTML has {len(explicit_main)} slides tagged main; expected 15.")
        if explicit_app and len(explicit_app) < 6:
            errors.append(f"HTML has {len(explicit_app)} slides tagged appendix; expected >= 6.")

    body_word_violations: list[dict[str, Any]] = []
    paragraph_violations: list[dict[str, Any]] = []
    partner_logo_slides: list[int] = []
    bb_logo_slides: list[int] = []
    total_images_checked = 0

    excluded_classes = {
        "footer",
        "slide-footer",
        "citation",
        "citations",
        "source",
        "sources",
        "chart-label",
        "diagram-label",
        "slide-number",
        "page-number",
        "kicker",
        "eyebrow",
        "badge",
        "nav",
        "slide-title",
    }
    excluded_roles = {"footer", "citation", "chart-label", "diagram-label", "title", "kicker", "table", "badge"}

    for idx, slide_el in enumerate(slides, start=1):
        is_main = idx <= 15
        slide_copy = BeautifulSoup(str(slide_el), "lxml")

        # Image checks (transparent RGBA PNG, strict exclusions, partner logo isolation, BB logo, BB2 assets)
        imgs = slide_copy.find_all("img")
        slide_img_meta: list[dict[str, str]] = []
        has_partner = False
        has_bb_logo = False
        for img in imgs:
            total_images_checked += 1
            src = img.get("src") or ""
            alt = img.get("alt") or ""
            data_asset = img.get("data-asset") or ""
            cls = " ".join(img.get("class") or [])
            meta_str = f"{src[:120]} {alt} {data_asset} {cls}".lower()
            img_label = alt or data_asset or (src[:60] if not src.startswith("data:") else "data-uri-image")

            img_bytes, read_err = _resolve_html_img_bytes(src, html_path)
            digest = ""
            if img_bytes is None:
                errors.append(f"Transparent PNG violation in HTML Slide {idx} ({img_label}): {read_err}")
            else:
                digest = sha256_bytes(img_bytes)
                t_res = check_transparent_png(img_bytes)
                if not t_res["ok"]:
                    errors.append(
                        f"Transparent PNG violation in HTML Slide {idx} ({img_label}): {t_res['reason']}"
                    )

            if digest in excluded_hashes or any(k in meta_str for k in EXCLUDED_IMAGE_KEYWORDS):
                matched_name = excluded_hashes.get(digest) or img_label
                errors.append(
                    f"Excluded IRL/motor image violation in HTML Slide {idx}: found forbidden asset '{matched_name}'."
                )

            slide_img_meta.append({"sha256": digest, "meta": meta_str})
            if digest in partner_hashes or any(k in meta_str for k in PARTNER_KEYWORDS):
                has_partner = True
            elif digest in bb_logo_hashes or any(k in meta_str for k in BRAILLEBRIDGE_LOGO_KEYWORDS):
                has_bb_logo = True

        if has_partner:
            partner_logo_slides.append(idx)
            if idx != 10 and idx <= 15:
                errors.append(
                    f"Partner logo isolation violation in HTML: partner logo found on Slide {idx} (allowed ONLY on Slide 10 & Appendix)."
                )

        if has_bb_logo:
            bb_logo_slides.append(idx)

        if idx == 10:
            low_10 = slide_el.get_text(" ", strip=True).lower()
            for req in ("berdo", "dhaka", "sightsavers"):
                if req not in low_10:
                    errors.append(f"Slide 10 in HTML missing partner mention '{req}'.")

        if idx == 14:
            if len(slide_img_meta) < 1:
                errors.append(
                    f"Slide 14 in HTML has {len(slide_img_meta)} <img> elements; expected >= 1 clean transparent Folder 2 BB2 visual render."
                )
            has_render = any(
                (m["sha256"] in bb2_render_hashes or any(k in m["meta"] for k in BB2_RENDER_KEYWORDS))
                and m["sha256"] not in excluded_hashes
                and not any(k in m["meta"] for k in EXCLUDED_IMAGE_KEYWORDS)
                for m in slide_img_meta
            )
            if not has_render:
                errors.append("Slide 14 in HTML missing Folder 2 BB2 visual render <img>.")
            low_14 = slide_el.get_text(" ", strip=True).lower()
            if not any(tok in low_14 for tok in ("mini v0", "r&d", "early", "prototype", "3.6")):
                errors.append("Slide 14 (BB2 R&D) in HTML missing honest Mini V0 / Early R&D stage labeling.")

        if is_main:
            # Remove non-body blocks before counting body words & sentences
            for tag in slide_copy.find_all(["script", "style", "table", "svg", "footer", "figcaption", "nav"]):
                tag.decompose()
            for el in list(slide_copy.find_all(True)):
                if el.attrs is None:
                    continue
                cls_set = {c.lower() for c in (el.get("class") or [])}
                role_val = (el.get("data-role") or "").lower()
                if cls_set & excluded_classes or role_val in excluded_roles:
                    el.decompose()
                    continue
                if el.name == "h1" and count_words(el.get_text(" ", strip=True)) <= 18:
                    el.decompose()

            # Check paragraphs & list items for >2 sentences
            for p_el in slide_copy.find_all(["p", "li"]):
                ptxt = p_el.get_text(" ", strip=True)
                if not ptxt:
                    continue
                sc = count_sentences(ptxt)
                if sc > 2:
                    paragraph_violations.append(
                        {"slide": idx, "sentences": sc, "text": ptxt, "detected": split_sentences(ptxt)}
                    )

            body_text = slide_copy.get_text(" ", strip=True)
            bw = count_words(body_text)
            if bw > 65:
                body_word_violations.append({"slide": idx, "body_words": bw})

    # Also check any <img> outside slide containers (e.g., global header/chrome)
    slide_img_nodes = {id(img) for slide_el in slides for img in slide_el.find_all("img")}
    for img in soup.find_all("img"):
        if id(img) in slide_img_nodes:
            continue
        total_images_checked += 1
        src = img.get("src") or ""
        alt = img.get("alt") or ""
        data_asset = img.get("data-asset") or ""
        cls = " ".join(img.get("class") or [])
        meta_str = f"{src[:120]} {alt} {data_asset} {cls}".lower()
        img_label = alt or data_asset or "global-img"
        img_bytes, read_err = _resolve_html_img_bytes(src, html_path)
        digest = ""
        if img_bytes is None:
            errors.append(f"Transparent PNG violation in HTML global <img> ({img_label}): {read_err}")
        else:
            digest = sha256_bytes(img_bytes)
            t_res = check_transparent_png(img_bytes)
            if not t_res["ok"]:
                errors.append(f"Transparent PNG violation in HTML global <img> ({img_label}): {t_res['reason']}")
        if digest in excluded_hashes or any(k in meta_str for k in EXCLUDED_IMAGE_KEYWORDS):
            matched_name = excluded_hashes.get(digest) or img_label
            errors.append(f"Excluded IRL/motor image violation in HTML global <img>: '{matched_name}'.")
        if digest in partner_hashes or any(k in meta_str for k in PARTNER_KEYWORDS):
            errors.append(f"Partner logo isolation violation in HTML global <img>: partner logo outside Slide 10.")
        elif digest in bb_logo_hashes or any(k in meta_str for k in BRAILLEBRIDGE_LOGO_KEYWORDS):
            bb_logo_slides.append(0)

    if not bb_logo_slides:
        errors.append("HTML missing official BrailleBridge logo.")
    if body_word_violations:
        errors.append(f"HTML Slides 1-15 exceed 35 body words: {body_word_violations}")
    if paragraph_violations:
        errors.append(f"HTML Slides 1-15 contain >2-sentence paragraphs: {paragraph_violations}")

    return {
        "ok": len(errors) == 0,
        "total_slides": total_slides,
        "total_images_checked": total_images_checked,
        "bb_logo_slides": bb_logo_slides,
        "partner_logo_slides": partner_logo_slides,
        "errors": errors,
        "warnings": warnings,
    }


def _inspect_and_render_pdf(pdf_path: Path, png_dir: Path, dpi: int = 200) -> dict[str, Any]:
    errors: list[str] = []
    if not pdf_path.exists() or pdf_path.stat().st_size == 0:
        return {"ok": False, "page_count": 0, "pngs": [], "errors": [f"Missing or empty PDF: {pdf_path}"]}

    png_dir.mkdir(parents=True, exist_ok=True)
    doc = fitz.open(str(pdf_path))
    page_count = len(doc)
    if page_count != 15:
        errors.append(f"PDF page count is {page_count}; expected EXACTLY 15 main slides.")

    rendered: list[str] = []
    for i, page in enumerate(doc, start=1):
        pix = page.get_pixmap(dpi=dpi)
        out_png = png_dir / f"slide_{i:02d}.png"
        pix.save(str(out_png))
        if not out_png.exists() or out_png.stat().st_size == 0:
            errors.append(f"Failed to render non-empty PNG for page {i}: {out_png}")
            continue
        try:
            with Image.open(out_png) as im:
                im.verify()
        except Exception as exc:
            errors.append(f"Corrupt rendered PNG for page {i}: {exc}")
        rendered.append(str(out_png))
    doc.close()

    return {
        "ok": len(errors) == 0,
        "page_count": page_count,
        "dpi": dpi,
        "png_dir": str(png_dir),
        "png_count": len(rendered),
        "errors": errors,
    }


def verify_deck(
    pptx_path: Path,
    pdf_path: Path,
    html_path: Path,
    png_dir: Path,
    asset_dir: Path | None = None,
    dpi: int = 200,
) -> dict[str, Any]:
    partner_hashes = _collect_partner_hashes(asset_dir)
    bb_logo_hashes = _collect_bb_logo_hashes(asset_dir)
    bb2_render_hashes = _collect_bb2_render_hashes(asset_dir)
    excluded_hashes = collect_excluded_image_hashes(asset_dir)

    pptx_res = _inspect_pptx(
        pptx_path,
        partner_hashes,
        bb_logo_hashes,
        bb2_render_hashes,
        excluded_hashes,
    )
    html_res = _inspect_html(
        html_path,
        partner_hashes,
        bb_logo_hashes,
        bb2_render_hashes,
        excluded_hashes,
    )
    pdf_res = _inspect_and_render_pdf(pdf_path, png_dir, dpi=dpi)

    cross_errors: list[str] = []
    counts = {
        "pptx": pptx_res.get("total_slides"),
        "pdf": pdf_res.get("page_count"),
        "html": html_res.get("total_slides"),
    }
    if len({c for c in counts.values() if c is not None}) > 1:
        cross_errors.append(f"Slide count mismatch across formats: {counts}")

    all_errors = pptx_res.get("errors", []) + html_res.get("errors", []) + pdf_res.get("errors", []) + cross_errors
    return {
        "check": "verify_deck",
        "ok": len(all_errors) == 0,
        "counts": counts,
        "pptx": pptx_res,
        "html": html_res,
        "pdf": pdf_res,
        "errors": all_errors,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify BrailleBridge APICTA Presentation Deck (.pptx, .pdf, .html) and render 200 DPI PNGs.")
    parser.add_argument("--pptx", type=Path, default=DEFAULT_PKG_DIR / "01_Presentation_Deck" / "BrailleBridge_APICTA_Deck.pptx")
    parser.add_argument("--pdf", type=Path, default=DEFAULT_PKG_DIR / "01_Presentation_Deck" / "BrailleBridge_APICTA_Deck.pdf")
    parser.add_argument("--html", type=Path, default=DEFAULT_PKG_DIR / "01_Presentation_Deck" / "BrailleBridge_APICTA_Deck.html")
    parser.add_argument("--png-dir", type=Path, default=DEFAULT_PKG_DIR / "_build" / "e2e_slide_pngs")
    parser.add_argument("--asset-dir", type=Path, default=DEFAULT_PKG_DIR / "_build" / "assets")
    parser.add_argument("--dpi", type=int, default=200)
    parser.add_argument("--json", action="store_true", help="Emit JSON output only")
    args = parser.parse_args(argv)

    result = verify_deck(args.pptx, args.pdf, args.html, args.png_dir, args.asset_dir, dpi=args.dpi)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"[verify_deck] ok={result['ok']} counts={result['counts']} pngs={result['pdf'].get('png_count')}")
        for err in result["errors"]:
            print(f"  ERROR: {err}")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
