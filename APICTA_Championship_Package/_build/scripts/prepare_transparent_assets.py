import os
import shutil
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"c:\Projects\braile_bridge")
SRC_ASSETS = ROOT / "APICTA_Championship_Package" / "_build" / "assets"
DST_ASSETS = ROOT / "APICTA_Championship_Package" / "_build" / "assets_transparent"

DIRS = [
    "logos",
    "logos/partners",
    "bb1",
    "pcb",
    "desktop",
    "bb2",
    "charts",
]


def ensure_clean_dirs():
    # Create target directories cleanly (keeping charts if already generated or recreating)
    for d in DIRS:
        (DST_ASSETS / d).mkdir(parents=True, exist_ok=True)


def save_rgba(img: Image.Image, dst_path: Path):
    rgba = img.convert("RGBA")
    rgba.save(dst_path, format="PNG")


def copy_rgba_png(src_path: Path, dst_path: Path):
    with Image.open(src_path) as im:
        save_rgba(im, dst_path)


def rounded_rect_alpha_mask(width: int, height: int, box: tuple[int, int, int, int], radius: int, scale: int = 4) -> Image.Image:
    """Create a supersampled anti-aliased rounded-rectangle L mask."""
    mask_hi = Image.new("L", (width * scale, height * scale), 0)
    draw = ImageDraw.Draw(mask_hi)
    x0, y0, x1, y1 = [v * scale for v in box]
    draw.rounded_rectangle([x0, y0, x1, y1], radius=radius * scale, fill=255)
    return mask_hi.resize((width, height), Image.Resampling.LANCZOS)


def apply_rounded_frame(src_path: Path, dst_path: Path, margin_x: int, margin_y: int, radius: int):
    with Image.open(src_path) as im:
        rgba = im.convert("RGBA")
        w, h = rgba.size
        mask = rounded_rect_alpha_mask(w, h, (margin_x, margin_y, w - margin_x - 1, h - margin_y - 1), radius=radius)
        arr = np.array(rgba)
        arr[:, :, 3] = np.minimum(arr[:, :, 3], np.array(mask))
        Image.fromarray(arr, mode="RGBA").save(dst_path, format="PNG")


def floodfill_border_bg(arr_rgb: np.ndarray, bg_dist: np.ndarray, hard_thresh: float, soft_thresh: float, extra_seed_mask: np.ndarray | None = None) -> np.ndarray:
    """
    Remove edge-connected background using 4-connected flood fill on bg_dist <= hard_thresh,
    with smooth anti-aliased alpha transition within 2px of the flood-filled region.
    Returns RGBA uint8 numpy array.
    """
    h, w, _ = arr_rgb.shape
    cand = bg_dist <= hard_thresh
    # 4-connected components
    labeled, _ = ndimage.label(cand)
    border_labels = set(labeled[0, :].tolist()) | set(labeled[-1, :].tolist()) | set(labeled[:, 0].tolist()) | set(labeled[:, -1].tolist())
    border_labels.discard(0)
    bg_mask = np.isin(labeled, list(border_labels))

    if extra_seed_mask is not None:
        extra_labels = set(labeled[extra_seed_mask].tolist())
        extra_labels.discard(0)
        if extra_labels:
            bg_mask |= np.isin(labeled, list(extra_labels))

    alpha = np.full((h, w), 255.0, dtype=np.float32)
    alpha[bg_mask] = 0.0

    # Smooth anti-aliased fringe on 1-2px ring adjacent to bg_mask
    if soft_thresh > hard_thresh:
        ring = ndimage.binary_dilation(bg_mask, iterations=2) & (~bg_mask)
        t = np.clip((bg_dist[ring] - hard_thresh) / (soft_thresh - hard_thresh), 0.0, 1.0)
        alpha[ring] = t * 255.0

    out = np.dstack([arr_rgb.astype(np.uint8), np.clip(np.round(alpha), 0, 255).astype(np.uint8)])
    return out


def remove_view_top_2d_bg(src_path: Path, dst_path: Path):
    with Image.open(src_path) as im:
        rgb = np.array(im.convert("RGB"), dtype=np.float32)
    h, w, _ = rgb.shape
    bg_color = np.array([248.0, 249.0, 251.0], dtype=np.float32)
    dist = np.linalg.norm(rgb - bg_color, axis=2)

    # Extra seeds strictly in top title strip (y < 75) and bottom legend strip (y > 1655)
    # so letter counters ('e', 'o', 'B', '4', etc.) also become transparent cleanly.
    yy, _ = np.mgrid[0:h, 0:w]
    extra_seed = ((yy < 75) | (yy > 1655)) & (dist <= 10.0)

    rgba_arr = floodfill_border_bg(rgb, dist, hard_thresh=14.0, soft_thresh=28.0, extra_seed_mask=extra_seed)
    Image.fromarray(rgba_arr, mode="RGBA").save(dst_path, format="PNG")


def remove_bb2_studio_gradient(src_path: Path, dst_path: Path):
    with Image.open(src_path) as im:
        rgb = np.array(im.convert("RGB"), dtype=np.float32)
    h, w, _ = rgb.shape
    yy, xx = np.mgrid[0:h, 0:w]
    yn = yy.astype(np.float64) / h
    xn = xx.astype(np.float64) / w

    # Fit 2D degree-2 polynomial to top/left/right 15px border (pure background)
    bmask = (yy < 15) | (xx < 15) | (xx >= w - 15)
    X_b = np.column_stack([
        np.ones(bmask.sum()), xn[bmask], yn[bmask],
        xn[bmask] ** 2, xn[bmask] * yn[bmask], yn[bmask] ** 2,
    ])
    X_all = np.column_stack([
        np.ones(h * w), xn.ravel(), yn.ravel(),
        (xn ** 2).ravel(), (xn * yn).ravel(), (yn ** 2).ravel(),
    ])
    bg_fit = np.zeros_like(rgb, dtype=np.float32)
    for c in range(3):
        coef, *_ = np.linalg.lstsq(X_b, rgb[bmask, c], rcond=None)
        bg_fit[:, :, c] = (X_all @ coef).reshape(h, w).astype(np.float32)

    dist = np.linalg.norm(rgb - bg_fit, axis=2)
    rgba_arr = floodfill_border_bg(rgb, dist, hard_thresh=5.5, soft_thresh=14.0)
    Image.fromarray(rgba_arr, mode="RGBA").save(dst_path, format="PNG")


def remove_bb2_miniv0_bg(src_path: Path, dst_path: Path):
    with Image.open(src_path) as im:
        rgb = np.array(im.convert("RGB"), dtype=np.float32)
    h, w, _ = rgb.shape
    bg_color = np.array([238.0, 246.5, 255.0], dtype=np.float32)
    dist = np.linalg.norm(rgb - bg_color, axis=2)

    # Also seed enclosed #EEF6FF in top title strip (y < 65) and exact #EEF6FF cutouts inside CAD
    yy, _ = np.mgrid[0:h, 0:w]
    extra_seed = ((yy < 65) & (dist <= 8.0)) | (dist <= 3.5)

    rgba_arr = floodfill_border_bg(rgb, dist, hard_thresh=12.0, soft_thresh=24.0, extra_seed_mask=extra_seed)
    Image.fromarray(rgba_arr, mode="RGBA").save(dst_path, format="PNG")


def remove_pure_white_diagram_bg(src_path: Path, dst_path: Path):
    """Remove pure white (255,255,255) canvas cleanly with de-haloed anti-aliased edges."""
    with Image.open(src_path) as im:
        rgb = np.array(im.convert("RGB"), dtype=np.float32)
    m = rgb.min(axis=2)
    # Soft ramp: m >= 248 -> alpha=0, m <= 228 -> alpha=255
    alpha = np.clip((248.0 - m) / (248.0 - 228.0), 0.0, 1.0)

    # Un-premultiply foreground color against white (255,255,255) to eliminate white fringes
    out_rgb = rgb.copy()
    nz = alpha > 0.02
    for c in range(3):
        fg = (rgb[:, :, c][nz] - 255.0 * (1.0 - alpha[nz])) / alpha[nz]
        out_rgb[:, :, c][nz] = np.clip(fg, 0.0, 255.0)

    out_rgba = np.dstack([
        np.clip(np.round(out_rgb), 0, 255).astype(np.uint8),
        np.clip(np.round(alpha * 255.0), 0, 255).astype(np.uint8),
    ])
    Image.fromarray(out_rgba, mode="RGBA").save(dst_path, format="PNG")


def build_all():
    ensure_clean_dirs()

    # 1. Official BrailleBridge logos
    for name in [
        "logo-braille.png",
        "logo-braille-on-orange.png",
        "logo-wordmark.png",
        "logo-mark.png",
    ]:
        copy_rgba_png(SRC_ASSETS / "logos" / name, DST_ASSETS / "logos" / name)

    # 2. Partner logos (Slide 10 ONLY) — RGBA PNGs only
    for name in [
        "berdo-new-logo-Z-1.png",
        "du-logo.png",
        "sightsavers-logo.png",
        "একুশে_পদক.png",
    ]:
        copy_rgba_png(SRC_ASSETS / "logos" / "partners" / name, DST_ASSETS / "logos" / "partners" / name)

    # 3. BB1 renders (9 RGBA PNGs)
    for p in sorted((SRC_ASSETS / "bb1").glob("*.png")):
        copy_rgba_png(p, DST_ASSETS / "bb1" / p.name)

    # 4. PCB v4 renders (4 3D RGBA + 2D top composite with transparent outer margin)
    for name in [
        "view_iso_3d.png",
        "view_top_3d.png",
        "view_bottom_3d.png",
        "view_esp32_3d.png",
    ]:
        copy_rgba_png(SRC_ASSETS / "pcb" / name, DST_ASSETS / "pcb" / name)
    remove_view_top_2d_bg(SRC_ASSETS / "pcb" / "view_top_2d.png", DST_ASSETS / "pcb" / "view_top_2d.png")

    # 5. Desktop Light-mode screenshots -> rounded-corner transparent outer frame
    for name in [
        "light_student.png",
        "light_teacher.png",
        "light_exports.png",
        "light_learn.png",
    ]:
        apply_rounded_frame(SRC_ASSETS / "desktop" / name, DST_ASSETS / "desktop" / name, margin_x=22, margin_y=18, radius=20)

    # 6. BB2 (ONLY the 13 Folder 2 visuals — ZERO proto_* / crop_motor* / crop_servo*)
    for name in ["bb2_tablet_hero.png", "bb2_tablet_cutaway.png"]:
        remove_bb2_studio_gradient(SRC_ASSETS / "bb2" / name, DST_ASSETS / "bb2" / name)

    apply_rounded_frame(SRC_ASSETS / "bb2" / "bb2_macro_dots.png", DST_ASSETS / "bb2" / "bb2_macro_dots.png", margin_x=18, margin_y=16, radius=28)

    for name in [
        "bb2_pin_cross_section.png",
        "bb2_scale_comparison.png",
        "bb2_chart_cost_per_cell.png",
        "bb2_chart_actuators_doc.png",
        "bb2_chart_write_time.png",
    ]:
        remove_pure_white_diagram_bg(SRC_ASSETS / "bb2" / name, DST_ASSETS / "bb2" / name)

    for name in [
        "bb2_miniv0_exploded.png",
        "bb2_miniv0_bridge_top.png",
        "bb2_miniv0_carriage_levers.png",
        "bb2_miniv0_cutaway_iso.png",
        "bb2_miniv0_cutaway_front.png",
    ]:
        remove_bb2_miniv0_bg(SRC_ASSETS / "bb2" / name, DST_ASSETS / "bb2" / name)

    print("Built transparent assets in", DST_ASSETS)


if __name__ == "__main__":
    build_all()
