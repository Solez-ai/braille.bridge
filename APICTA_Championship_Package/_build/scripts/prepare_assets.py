import io
import os
import shutil
import sys
import zipfile
from pathlib import Path

import pymupdf
from PIL import Image

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"c:\Projects\braile_bridge")
ASSETS_DIR = ROOT / "APICTA_Championship_Package" / "_build" / "assets"
BRAIN_DIR = Path(r"C:\Users\Samin Yeasar\.gemini\antigravity\brain\892defb0-e231-43c2-8bb9-8fd64cc35d5d")
BB2_ARCHIVE = Path(r"C:\Projects\BrailleBridge2\BrailleBridge_Everything")
DOCS_2 = ROOT / "Indonesia Version Docs" / "2"

DIRS = [
    "logos",
    "logos/partners",
    "bb1",
    "pcb",
    "field",
    "desktop",
    "bb2",
    "charts",
]


def ensure_dirs():
    for d in DIRS:
        (ASSETS_DIR / d).mkdir(parents=True, exist_ok=True)


def copy_files():
    # 1. Official BrailleBridge logos
    logo_src = ROOT / "website" / "assets" / "logo"
    logo_names = [
        "logo-braille.png",
        "logo-braille-on-orange.png",
        "logo-wordmark.png",
        "logo-wordmark-on-orange.png",
        "logo-mark.png",
        "logo-mark-orange.png",
    ]
    for name in logo_names:
        shutil.copy2(logo_src / name, ASSETS_DIR / "logos" / name)

    # 2. Partner logos (strictly isolated to Slide 10 / optional A7)
    berdo_dir = ROOT / "website" / "newsection" / "BERDO"
    du_dir = ROOT / "website" / "newsection" / "DU"
    partners_dst = ASSETS_DIR / "logos" / "partners"
    shutil.copy2(berdo_dir / "berdo-new-logo-Z-1.png", partners_dst / "berdo-new-logo-Z-1.png")
    shutil.copy2(berdo_dir / "একুশে_পদক.png", partners_dst / "একুশে_পদক.png")
    shutil.copy2(du_dir / "sightsavers-logo.png", partners_dst / "sightsavers-logo.png")
    shutil.copy2(du_dir / "du-logo.webp", partners_dst / "du-logo.webp")
    # Convert du-logo.webp to true RGBA PNG for python-pptx
    with Image.open(du_dir / "du-logo.webp") as im:
        im.convert("RGBA").save(partners_dst / "du-logo.png", format="PNG")

    # 3. BB1 product renders (all 9 PNGs)
    bb1_src = ROOT / "website" / "assets" / "images"
    bb1_names = [
        "hero-device.png",
        "device-top-refined.png",
        "shot-01-front-switches.png",
        "shot-02-angle-wedge.png",
        "shot-04-iso-switches.png",
        "shot-06-hinge-back.png",
        "shot-08-top-switches.png",
        "shot-09-bottom-bay.png",
        "shot-10-side-profile.png",
    ]
    for name in bb1_names:
        shutil.copy2(bb1_src / name, ASSETS_DIR / "bb1" / name)

    # 4. PCB v4 renders (all 5 PNGs)
    pcb_src = ROOT / "website" / "assets" / "pcb"
    pcb_names = [
        "view_iso_3d.png",
        "view_top_3d.png",
        "view_bottom_3d.png",
        "view_esp32_3d.png",
        "view_top_2d.png",
    ]
    for name in pcb_names:
        shutil.copy2(pcb_src / name, ASSETS_DIR / "pcb" / name)

    # 5. Field validation photos (BERDO + DU)
    field_dst = ASSETS_DIR / "field"
    berdo_pics = berdo_dir / "MY PICS"
    # Re-save {A1BDCE99-11C5-469B-898C-038332B79CE4}.png (actually JPEG bytes) as genuine PNG
    with Image.open(berdo_pics / "{A1BDCE99-11C5-469B-898C-038332B79CE4}.png") as im:
        im.convert("RGB").save(field_dst / "berdo_banner_samin.png", format="PNG")

    berdo_map = {
        "8801716016562_s_whatsapp_net-AC00EDF1D2231C2ED27F3FFE1C5482B4.jpg": "berdo_saidul_huq_testing.jpg",
        "8801716016562_s_whatsapp_net-AC654419D6FC5E6EE1720FC7984E0BA5.jpg": "berdo_hands_chording.jpg",
        "8801716016562_s_whatsapp_net-AC3B8B060C6830059D7BAA385D309341.jpg": "berdo_saidul_samin_portrait.jpg",
    }
    for src_name, dst_name in berdo_map.items():
        shutil.copy2(berdo_pics / src_name, field_dst / dst_name)

    du_photos = [
        "du-photo-1-plaque.png",
        "du-photo-2-brailler.png",
        "du-photo-3-testing.jpg",
        "du-photo-4-guided.jpg",
    ]
    for name in du_photos:
        shutil.copy2(du_dir / name, field_dst / name)

    # 6. Desktop light-mode screenshots
    desktop_names = [
        "light_student.png",
        "light_teacher.png",
        "light_exports.png",
        "light_learn.png",
    ]
    for name in desktop_names:
        shutil.copy2(BRAIN_DIR / name, ASSETS_DIR / "desktop" / name)


def extract_bb2_assets():
    bb2_dst = ASSETS_DIR / "bb2"

    # A. Extract word/media/image1..8.png from BrailleBridge2_Research_Case_Study.docx
    docx_path = DOCS_2 / "BrailleBridge2_Research_Case_Study.docx"
    docx_media_map = {
        "word/media/image1.png": "bb2_tablet_hero.png",
        "word/media/image2.png": "bb2_chart_cost_per_cell.png",
        "word/media/image3.png": "bb2_chart_actuators_doc.png",
        "word/media/image4.png": "bb2_scale_comparison.png",
        "word/media/image5.png": "bb2_pin_cross_section.png",
        "word/media/image6.png": "bb2_tablet_cutaway.png",
        "word/media/image7.png": "bb2_macro_dots.png",
        "word/media/image8.png": "bb2_chart_write_time.png",
    }
    with zipfile.ZipFile(docx_path, "r") as zf:
        for zpath, out_name in docx_media_map.items():
            raw = zf.read(zpath)
            with Image.open(io.BytesIO(raw)) as im:
                im.save(bb2_dst / out_name, format="PNG")

    # B. Extract PDF xref=273, 314, 353, 365, 369 from Folder 2 Sketches PDF -> clean PNGs
    pdf_path = DOCS_2 / "Early Stage Pre Development Beta Braille Bridge 2 Sketches - 3D Models Generated for Visual Inspection.pdf"
    xref_map = {
        273: "bb2_miniv0_exploded.png",
        314: "bb2_miniv0_bridge_top.png",
        353: "bb2_miniv0_carriage_levers.png",
        365: "bb2_miniv0_cutaway_iso.png",
        369: "bb2_miniv0_cutaway_front.png",
    }
    doc = pymupdf.open(pdf_path)
    for xref, out_name in xref_map.items():
        img_dict = doc.extract_image(xref)
        with Image.open(io.BytesIO(img_dict["image"])) as im:
            im.save(bb2_dst / out_name, format="PNG")
    doc.close()

    # C. Cleanly crop crop_motor.jpg, crop_servos.jpg, crop_servo_tilted.jpg -> zero collage seams/borders
    with Image.open(BB2_ARCHIVE / "crop_motor.jpg") as im:
        # Remove left white margin (x<20), top collage sliver (y<156), bottom white margin (y>=437)
        cropped = im.crop((20, 156, 396, 437))
        cropped.save(bb2_dst / "proto_motor_clean.png", format="PNG")

    with Image.open(BB2_ARCHIVE / "crop_servos.jpg") as im:
        # Remove left white margin (x<20) and top white border (y<44)
        cropped = im.crop((20, 44, 396, 457))
        cropped.save(bb2_dst / "proto_servos_clean.png", format="PNG")

    with Image.open(BB2_ARCHIVE / "crop_servo_tilted.jpg") as im:
        # Remove left-edge collage sliver (x<79), right margin (x>=304), top margin (y<44), bottom margin (y>=894)
        # Upper angled servo view: y in [44, 325)
        upper = im.crop((79, 44, 304, 325))
        upper.save(bb2_dst / "proto_servo_tilted_clean.png", format="PNG")
        # Lower upright seated servo view: y in [329, 894)
        lower = im.crop((79, 329, 304, 894))
        lower.save(bb2_dst / "proto_servo_upright_clean.png", format="PNG")


def verify_all_images():
    failures = []
    count = 0
    for root, _, files in os.walk(ASSETS_DIR):
        for fn in sorted(files):
            p = Path(root) / fn
            if p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}:
                count += 1
                try:
                    with Image.open(p) as im:
                        fmt = im.format
                        size = im.size
                        mode = im.mode
                        im.verify()
                    expected = {".png": "PNG", ".jpg": "JPEG", ".jpeg": "JPEG", ".webp": "WEBP"}[p.suffix.lower()]
                    if fmt != expected:
                        failures.append(f"{p}: expected format {expected}, got {fmt}")
                    else:
                        rel = p.relative_to(ASSETS_DIR)
                        print(f"OK  {str(rel):45s} {fmt:4s} {size[0]:4d}x{size[1]:<4d} {mode}")
                except Exception as exc:
                    failures.append(f"{p}: {exc}")
    print(f"\nVerified {count} image files, {len(failures)} failures.")
    if failures:
        for f in failures:
            print("FAIL:", f)
        raise SystemExit(1)


if __name__ == "__main__":
    ensure_dirs()
    copy_files()
    extract_bb2_assets()
    verify_all_images()
