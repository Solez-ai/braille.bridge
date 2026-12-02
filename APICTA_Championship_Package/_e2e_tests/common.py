"""Shared constants, truth tables, and text/asset utilities for BrailleBridge E2E tests."""

from __future__ import annotations

import hashlib
import io
import re
from pathlib import Path
from typing import Any, Iterable

from PIL import Image

REPO_ROOT = Path(r"c:\Projects\braile_bridge")
DEFAULT_PKG_DIR = REPO_ROOT / "APICTA_Championship_Package"
DEFAULT_DOWNLOADS_DIR = Path(r"C:\Users\Samin Yeasar\Downloads\APICTA_Championship_Package")

EXPECTED_DELIVERABLES: list[str] = [
    "01_Presentation_Deck/BrailleBridge_APICTA_Deck.pptx",
    "01_Presentation_Deck/BrailleBridge_APICTA_Deck.pdf",
    "01_Presentation_Deck/BrailleBridge_APICTA_Deck.html",
    "02_Pitch_Script_and_Demo/BrailleBridge_APICTA_Pitch_Script_and_Demo.docx",
    "02_Pitch_Script_and_Demo/BrailleBridge_APICTA_Pitch_Script_and_Demo.pdf",
    "03_AsiaPacific_Expansion/BrailleBridge_22_Country_AsiaPacific_Expansion.xlsx",
    "03_AsiaPacific_Expansion/BrailleBridge_22_Country_AsiaPacific_Expansion.docx",
    "03_AsiaPacific_Expansion/BrailleBridge_22_Country_AsiaPacific_Expansion.pdf",
    "04_Judge_QA_CheatSheet/BrailleBridge_Top20_APICTA_Judge_QA.docx",
    "04_Judge_QA_CheatSheet/BrailleBridge_Top20_APICTA_Judge_QA.pdf",
]

# 22 named Asia-Pacific / APICTA economies from ORIGINAL_REQUEST.md R3
APAC_22_COUNTRIES: list[tuple[str, tuple[str, ...]]] = [
    ("Bangladesh", ("bangladesh",)),
    ("India", ("india",)),
    ("Indonesia", ("indonesia",)),
    ("Malaysia", ("malaysia",)),
    ("Thailand", ("thailand",)),
    ("Vietnam", ("vietnam", "viet nam")),
    ("Sri Lanka", ("sri lanka",)),
    ("Pakistan", ("pakistan",)),
    ("Nepal", ("nepal",)),
    ("Philippines", ("philippines", "the philippines")),
    ("China", ("china", "prc", "china (mainland)", "mainland china", "people's republic of china")),
    ("Hong Kong", ("hong kong", "hong kong sar", "hong kong, china")),
    ("Taiwan", ("taiwan", "chinese taipei", "taiwan, china")),
    ("Singapore", ("singapore",)),
    ("Brunei", ("brunei", "brunei darussalam")),
    ("Myanmar", ("myanmar", "burma")),
    ("Cambodia", ("cambodia",)),
    ("Laos", ("laos", "lao pdr", "lao people's democratic republic")),
    ("Japan", ("japan",)),
    ("South Korea", ("south korea", "republic of korea", "korea, rep.", "korea (south)")),
    ("Australia", ("australia",)),
    ("New Zealand", ("new zealand",)),
]

BRAND_HEX_PRIMARY = "001242"
BRAND_HEX_ACCENT = "FF7315"
BRAND_HEX_CANVAS = ("FAF6F0", "FFFDF9", "FFFFFF")

SOURCE_PARTNER_LOGO_PATHS: list[Path] = [
    REPO_ROOT / "website" / "newsection" / "BERDO" / "berdo-new-logo-Z-1.png",
    REPO_ROOT / "website" / "newsection" / "BERDO" / "Ashoka_logo.svg.webp",
    REPO_ROOT / "website" / "newsection" / "BERDO" / "CBI_logo_DEF_RGB.png",
    REPO_ROOT / "website" / "newsection" / "BERDO" / "world-bank-logo.png",
    REPO_ROOT / "website" / "newsection" / "BERDO" / "pngwing.com.png",
    REPO_ROOT / "website" / "newsection" / "BERDO" / "একুশে_পদক.png",
    REPO_ROOT / "website" / "newsection" / "DU" / "du-logo.webp",
    REPO_ROOT / "website" / "newsection" / "DU" / "sightsavers-logo.png",
]

SOURCE_BB2_PROTO_PATHS: list[Path] = [
    Path(r"C:\Projects\BrailleBridge2\BrailleBridge_Everything\crop_motor.jpg"),
    Path(r"C:\Projects\BrailleBridge2\BrailleBridge_Everything\crop_servos.jpg"),
    Path(r"C:\Projects\BrailleBridge2\BrailleBridge_Everything\crop_servo_tilted.jpg"),
]

SOURCE_BB2_DOCX = REPO_ROOT / "Indonesia Version Docs" / "2" / "BrailleBridge2_Research_Case_Study.docx"
SOURCE_BB2_PDF = (
    REPO_ROOT
    / "Indonesia Version Docs"
    / "2"
    / "Early Stage Pre Development Beta Braille Bridge 2 Sketches - 3D Models Generated for Visual Inspection.pdf"
)

PARTNER_KEYWORDS = (
    "berdo",
    "sightsavers",
    "du-logo",
    "du_logo",
    "dhaka_univ",
    "dhaka-univ",
    "ashoka",
    "cbi_logo",
    "world-bank",
    "world_bank",
    "ekushey",
    "rotary",
    "pngwing",
)

BRAILLEBRIDGE_LOGO_KEYWORDS = (
    "logo-braille",
    "logo-wordmark",
    "logo-mark",
    "braillebridge_logo",
    "braillebridge-logo",
    "bb_logo",
    "bb-logo",
)

BB2_RENDER_KEYWORDS = (
    "bb2_tablet",
    "bb2_cutaway",
    "bb2_render",
    "bb2_sketch",
    "bb2_voxel",
    "bb2_exploded",
    "bb2_bridge",
    "bb2_diagram",
    "bb2_macro",
    "bb2_miniv0",
    "bb2_pin",
    "bb2_scale",
    "bb2_3d",
    "case_study",
    "sketches",
    "folder2",
    "xref",
    "tablet_render",
    "full_page_tablet",
    "miniv0_render",
    "braillebridge2",
)

BB2_PROTO_KEYWORDS = (
    "crop_motor",
    "crop_servo",
    "crop_servos",
    "crop_servo_tilted",
    "bb2_proto",
    "bb2_motor",
    "bb2_servo",
    "mini_v0_proto",
    "prototype_motor",
    "prototype_servo",
)

EXCLUDED_IMAGE_KEYWORDS = (
    "crop_motor",
    "crop_servo",
    "crop_servos",
    "crop_servo_tilted",
    "proto_motor",
    "proto_servo",
    "proto_servos",
    "du-photo",
    "du_photo",
    "berdo_saidul",
    "berdo_hands",
    "berdo_banner",
    "my pics",
    "my_pics",
    "a1bdce99",
    "8801716016562",
)

_ABBREV_PATTERN = re.compile(
    r"\b(?:e\.g|i\.e|vs|approx|est|Dr|Mr|Ms|Mrs|Prof|Md|St|Fig|Eq|Sec|No|Inc|Ltd|et al|U\.S|U\.K)\.",
    re.IGNORECASE,
)
_URL_PATTERN = re.compile(r"https?://\S+", re.IGNORECASE)
_FILE_EXT_PATTERN = re.compile(
    r"\b[\w\-]+\.(?:exe|pptx|pdf|html|docx|xlsx|png|jpg|jpeg|webp|svg|ino|py|csv|txt)\b",
    re.IGNORECASE,
)
_IP_PATTERN = re.compile(r"\b\d{1,3}(?:\.\d{1,3}){3}\b")
_VERSION_PATTERN = re.compile(r"\bv\d+(?:\.\d+)+\b", re.IGNORECASE)
_DECIMAL_PATTERN = re.compile(r"\d+\.\d+")
_ELLIPSIS_PATTERN = re.compile(r"\.{2,}|…")
_WORD_PATTERN = re.compile(
    r"[$€£৳]?\d+(?:[.,]\d+)*%?\+?"
    r"|[\w\u0980-\u09FF]+(?:[-'’][\w\u0980-\u09FF]+)*"
)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def count_words(text: str) -> int:
    if not text:
        return 0
    return len(_WORD_PATTERN.findall(text))


def _mask_non_sentence_periods(text: str) -> str:
    masked = text
    for pat in (_URL_PATTERN, _FILE_EXT_PATTERN, _IP_PATTERN, _VERSION_PATTERN, _DECIMAL_PATTERN, _ABBREV_PATTERN):
        masked = pat.sub(lambda m: m.group(0).replace(".", "<DOT>"), masked)
    masked = _ELLIPSIS_PATTERN.sub("<ELLIPSIS>", masked)
    # Mask numbered list marker at line start like "1. " or "20. "
    masked = re.sub(r"(^|\n)\s*(\d{1,2})\.\s+", r"\1\2<DOT> ", masked)
    return masked


def split_sentences(text: str) -> list[str]:
    if not text or not text.strip():
        return []
    cleaned = re.sub(r"\s+", " ", text.strip())
    masked = _mask_non_sentence_periods(cleaned)
    parts = re.split(r"(?<=[.!?])\s+", masked)
    sentences: list[str] = []
    for part in parts:
        restored = part.replace("<DOT>", ".").replace("<ELLIPSIS>", "...").strip()
        if restored and re.search(r"[\w\u0980-\u09FF]", restored):
            sentences.append(restored)
    return sentences


def count_sentences(text: str) -> int:
    return len(split_sentences(text))


def match_country_name(cell_text: str) -> str | None:
    norm = re.sub(r"\s+", " ", (cell_text or "").strip().lower())
    # Strip trailing parenthetical footnotes like "Bangladesh [1]" or "China*"
    norm = re.sub(r"\[[^\]]*\]|\*", "", norm).strip()
    if not norm:
        return None
    for canonical, aliases in APAC_22_COUNTRIES:
        for alias in aliases:
            if norm == alias:
                return canonical
    # Secondary substring match ordered carefully so "chinese taipei" -> Taiwan before "china"
    ordered = sorted(APAC_22_COUNTRIES, key=lambda item: max(len(a) for a in item[1]), reverse=True)
    for canonical, aliases in ordered:
        for alias in aliases:
            if re.search(rf"(?<![a-z]){re.escape(alias)}(?![a-z])", norm):
                if canonical == "China" and ("taipei" in norm or "taiwan" in norm or "hong kong" in norm):
                    continue
                return canonical
    return None


def collect_known_hashes(paths: Iterable[Path]) -> dict[str, str]:
    hashes: dict[str, str] = {}
    for p in paths:
        if p.exists() and p.is_file():
            hashes[sha256_file(p)] = p.name
    return hashes


def collect_excluded_image_hashes(asset_dir: Path | None = None) -> dict[str, str]:
    """Collect SHA256 hashes of all forbidden IRL BERDO/DU photos and BB2 motor/servo photos."""
    paths: list[Path] = []

    berdo_pics = REPO_ROOT / "website" / "newsection" / "BERDO" / "MY PICS"
    if berdo_pics.exists():
        paths.extend(p for p in berdo_pics.rglob("*") if p.is_file())

    du_dir = REPO_ROOT / "website" / "newsection" / "DU"
    if du_dir.exists():
        paths.extend(p for p in du_dir.glob("du-photo-*") if p.is_file())

    bb2_everything = Path(r"C:\Projects\BrailleBridge2\BrailleBridge_Everything")
    if bb2_everything.exists():
        for pat in ("crop_*.jpg", "crop_*.jpeg", "crop_*.png"):
            paths.extend(p for p in bb2_everything.glob(pat) if p.is_file())
    paths.extend(SOURCE_BB2_PROTO_PATHS)

    search_asset_dirs: list[Path] = [DEFAULT_PKG_DIR / "_build" / "assets"]
    if asset_dir is not None and asset_dir not in search_asset_dirs:
        search_asset_dirs.append(asset_dir)

    for adir in search_asset_dirs:
        if not adir.exists():
            continue
        field_dir = adir / "field"
        if field_dir.exists():
            paths.extend(p for p in field_dir.rglob("*") if p.is_file())
        bb2_dir = adir / "bb2"
        if bb2_dir.exists():
            paths.extend(p for p in bb2_dir.glob("proto_*") if p.is_file())
        for p in adir.rglob("*"):
            if not p.is_file():
                continue
            low = p.name.lower()
            if low.startswith("proto_") or any(k in low for k in EXCLUDED_IMAGE_KEYWORDS):
                paths.append(p)

    return collect_known_hashes(paths)


def check_transparent_png(blob: bytes, min_transparent_ratio: float = 0.005) -> dict[str, Any]:
    """Verify embedded image bytes represent a PNG with an alpha channel and genuine transparent pixels."""
    if not blob:
        return {
            "ok": False,
            "format": "EMPTY",
            "mode": "",
            "width": 0,
            "height": 0,
            "transparent_ratio": 0.0,
            "reason": "empty image payload",
        }
    try:
        with Image.open(io.BytesIO(blob)) as im:
            fmt = (im.format or "").upper()
            mode = im.mode
            width, height = im.size
            if fmt != "PNG":
                return {
                    "ok": False,
                    "format": fmt or "UNKNOWN",
                    "mode": mode,
                    "width": width,
                    "height": height,
                    "transparent_ratio": 0.0,
                    "reason": f"image format is {fmt or 'UNKNOWN'}, expected transparent PNG",
                }
            if mode not in ("RGBA", "LA", "PA"):
                return {
                    "ok": False,
                    "format": fmt,
                    "mode": mode,
                    "width": width,
                    "height": height,
                    "transparent_ratio": 0.0,
                    "reason": f"PNG mode is {mode}, expected RGBA/LA/PA with alpha channel",
                }
            total_px = width * height
            if total_px <= 0:
                return {
                    "ok": False,
                    "format": fmt,
                    "mode": mode,
                    "width": width,
                    "height": height,
                    "transparent_ratio": 0.0,
                    "reason": "image has zero pixels",
                }
            alpha = im.convert("RGBA").getchannel("A")
            hist = alpha.histogram()
            trans_px = sum(hist[:250])
            ratio = trans_px / total_px
            if ratio <= min_transparent_ratio:
                return {
                    "ok": False,
                    "format": fmt,
                    "mode": mode,
                    "width": width,
                    "height": height,
                    "transparent_ratio": ratio,
                    "reason": (
                        f"PNG lacks transparent background pixels "
                        f"(alpha<250 ratio={ratio:.4%}, required > {min_transparent_ratio:.2%})"
                    ),
                }
            return {
                "ok": True,
                "format": fmt,
                "mode": mode,
                "width": width,
                "height": height,
                "transparent_ratio": ratio,
                "reason": "",
            }
    except Exception as exc:
        return {
            "ok": False,
            "format": "INVALID",
            "mode": "",
            "width": 0,
            "height": 0,
            "transparent_ratio": 0.0,
            "reason": f"failed to decode image as PNG: {exc}",
        }

