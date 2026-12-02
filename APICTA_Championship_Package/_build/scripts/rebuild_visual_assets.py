"""Generate transparent RGBA architectural graph-paper grid overlays,
brochure patchwork tile overlays, tactile Braille-dot decorative motifs, and
Poppins-styled editorial charts matching the BrailleBridge brochure design system."""

from __future__ import annotations

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import numpy as np
from PIL import Image, ImageDraw

PKG_DIR = Path(r"c:\Projects\braile_bridge\APICTA_Championship_Package")
BUILD_DIR = PKG_DIR / "_build"
FONTS_DIR = BUILD_DIR / "fonts"
ASSETS_DIR = BUILD_DIR / "assets_transparent"
GRIDS_DIR = ASSETS_DIR / "grids"
CHARTS_DIR = ASSETS_DIR / "charts"
DECOR_DIR = ASSETS_DIR / "decor"
for d in (GRIDS_DIR, CHARTS_DIR, DECOR_DIR):
    d.mkdir(parents=True, exist_ok=True)

for ttf in FONTS_DIR.glob("*.ttf"):
    fm.fontManager.addfont(str(ttf))
plt.rcParams["font.family"] = "Poppins"
plt.rcParams["axes.unicode_minus"] = False


def make_grid_png(out_path: Path, line_rgba: tuple[int, int, int, int], step: int = 38) -> None:
    w, h = 1920, 1080
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    for x in range(0, w, step):
        draw.line([(x, 0), (x, h)], fill=line_rgba, width=1)
    for y in range(0, h, step):
        draw.line([(0, y), (w, y)], fill=line_rgba, width=1)
    img.save(out_path, "PNG")
    print(f"Wrote grid: {out_path.name} ({out_path.stat().st_size:,} B)")


def make_patchwork_grid_png(
    out_path: Path,
    line_rgba: tuple[int, int, int, int],
    block_rgba: tuple[int, int, int, int],
    step: int = 38,
) -> None:
    """Brochure-style patchwork architectural grid overlay: subtle tonal rectangular tiles
    with crisp gridlines concentrated on alternating architectural zones, keeping >60% alpha=0."""
    w, h = 1920, 1080
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Architectural patchwork blocks (inspired directly by the orange brochure back cover!)
    zones = [
        (0, 0, 420, 260),
        (1340, 0, 1920, 340),
        (1460, 420, 1920, 1080),
        (0, 740, 540, 1080),
        (680, 0, 1140, 180),
    ]
    for x0, y0, x1, y1 in zones:
        draw.rectangle([x0, y0, x1, y1], fill=block_rgba)
        # Fine architectural grid inside highlighted patchwork zones
        for x in range(x0, x1, step):
            draw.line([(x, y0), (x, y1)], fill=line_rgba, width=1)
        for y in range(y0, y1, step):
            draw.line([(x0, y), (x1, y)], fill=line_rgba, width=1)

    # Global delicate architectural grid lines across canvas
    faint = (line_rgba[0], line_rgba[1], line_rgba[2], max(8, line_rgba[3] // 2))
    for x in range(0, w, step * 2):
        draw.line([(x, 0), (x, h)], fill=faint, width=1)
    for y in range(0, h, step * 2):
        draw.line([(0, y), (w, y)], fill=faint, width=1)

    # Subtle registration crosshairs at key architectural intersections
    cross_col = (line_rgba[0], line_rgba[1], line_rgba[2], min(110, line_rgba[3] * 2))
    for cx, cy in [(420, 260), (1340, 340), (1460, 420), (540, 740)]:
        draw.line([(cx - 10, cy), (cx + 10, cy)], fill=cross_col, width=2)
        draw.line([(cx, cy - 10), (cx, cy + 10)], fill=cross_col, width=2)

    img.save(out_path, "PNG")
    print(f"Wrote patchwork grid: {out_path.name} ({out_path.stat().st_size:,} B)")


def make_braille_motif_png(
    out_path: Path,
    filled_rgba: tuple[int, int, int, int],
    hollow_rgba: tuple[int, int, int, int],
    accent_rgba: tuple[int, int, int, int],
) -> None:
    """Crisp tactile 6-dot Braille decorative matrix spelling 'BRIDGE' (6 cells)
    as a high-res transparent graphic catch for headers, sidebars, and blueprint corners."""
    # Braille 6-dot masks for B-R-I-D-G-E (dots 1..6)
    cells = [
        {1, 2},          # B
        {1, 2, 3, 5},    # R
        {2, 4},          # I
        {1, 4, 5},       # D
        {1, 2, 4, 5},    # G
        {1, 5},          # E
    ]
    w, h = 460, 120
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    r = 10
    start_x = 24
    start_y = 22
    cell_gap = 72
    col_gap = 28
    row_gap = 28

    for ci, dots in enumerate(cells):
        cx0 = start_x + ci * cell_gap
        dot_pos = {
            1: (cx0, start_y),
            2: (cx0, start_y + row_gap),
            3: (cx0, start_y + row_gap * 2),
            4: (cx0 + col_gap, start_y),
            5: (cx0 + col_gap, start_y + row_gap),
            6: (cx0 + col_gap, start_y + row_gap * 2),
        }
        for d, (x, y) in dot_pos.items():
            if d in dots:
                col = accent_rgba if (ci in (0, 3) and d == 1) else filled_rgba
                draw.ellipse([x - r, y - r, x + r, y + r], fill=col)
            else:
                draw.ellipse([x - 4, y - 4, x + 4, y + 4], fill=hollow_rgba)

    img.save(out_path, "PNG")
    print(f"Wrote Braille motif: {out_path.name} ({out_path.stat().st_size:,} B)")


def chart_class30_cost() -> None:
    fig, ax = plt.subplots(figsize=(7.4, 3.6), dpi=220)
    fig.patch.set_alpha(0.0)
    ax.patch.set_alpha(0.0)

    labels = [
        "BrailleBridge 1\n(30× parts BOM)",
        "BrailleBridge 1\n(30× retail list)",
        "Orbit Writer\n(30× excl. phones)",
        "Perkins Classic\n(30× paper-only)",
        "Perkins SMART\n(30× single-screen)",
    ]
    values = [360, 900, 4470, 24300, 56850]
    colors = ["#FF7315", "#FF7315", "#6B7A99", "#001242", "#001242"]
    y = np.arange(len(labels))

    bars = ax.barh(y, values, height=0.56, color=colors, edgecolor="none")
    ax.invert_yaxis()
    ax.set_xlim(0, 71000)
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=10.5, fontweight="semibold", color="#001242")
    ax.xaxis.set_visible(False)
    for sp in ("top", "right", "bottom"):
        ax.spines[sp].set_visible(False)
    ax.spines["left"].set_color("#001242")
    ax.spines["left"].set_linewidth(1.5)
    ax.tick_params(axis="y", length=0, pad=10)

    notes = [
        "$360  (parts BOM)",
        "$900  (63× cheaper)",
        "$4,470  (+ 30 phones)",
        "$24,300",
        "$56,850",
    ]
    for bar, note, val in zip(bars, notes, values):
        col = "#FF7315" if val <= 900 else "#001242"
        ax.text(
            bar.get_width() + 950,
            bar.get_y() + bar.get_height() / 2,
            note,
            va="center",
            ha="left",
            fontsize=11,
            fontweight="bold",
            color=col,
        )

    plt.tight_layout(pad=0.5)
    out = CHARTS_DIR / "chart_class30_cost.png"
    fig.savefig(out, dpi=220, transparent=True)
    plt.close(fig)
    print(f"Wrote chart: {out.name}")


def chart_buy_to_give_3yr() -> None:
    fig, ax = plt.subplots(figsize=(7.0, 3.8), dpi=220)
    fig.patch.set_alpha(0.0)
    ax.patch.set_alpha(0.0)

    years = ["Year 1", "Year 2", "Year 3"]
    paid = [500, 2000, 5000]
    free = [236, 945, 2362]
    x = np.arange(len(years))
    w = 0.34

    b1 = ax.bar(x - w / 2 - 0.02, paid, width=w, color="#001242", label="Paid Units ($28.50 avg)")
    b2 = ax.bar(x + w / 2 + 0.02, free, width=w, color="#FF7315", label="Free Rural Units (Impact Fund)")

    ax.set_xticks(x)
    ax.set_xticklabels(years, fontsize=11.5, fontweight="bold", color="#001242")
    ax.set_ylim(0, 6100)
    ax.yaxis.set_visible(False)
    for sp in ("top", "right", "left"):
        ax.spines[sp].set_visible(False)
    ax.spines["bottom"].set_color("#001242")
    ax.spines["bottom"].set_linewidth(1.5)
    ax.tick_params(axis="x", length=0, pad=8)

    for bars, col in ((b1, "#001242"), (b2, "#FF7315")):
        for bar in bars:
            h = bar.get_height()
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                h + 130,
                f"{int(h):,}",
                ha="center",
                va="bottom",
                fontsize=11,
                fontweight="bold",
                color=col,
            )

    leg = ax.legend(frameon=False, loc="upper left", fontsize=10, ncol=1)
    for txt in leg.get_texts():
        txt.set_color("#001242")
        txt.set_fontweight("semibold")

    plt.tight_layout(pad=0.5)
    out = CHARTS_DIR / "chart_buy_to_give_3yr.png"
    fig.savefig(out, dpi=220, transparent=True)
    plt.close(fig)
    print(f"Wrote chart: {out.name}")


def chart_apac_markets() -> None:
    """Verified Top 8 APAC Blind + MSVI markets from IAPB Vision Atlas / GBD 2020."""
    fig, ax = plt.subplots(figsize=(6.8, 3.85), dpi=220)
    fig.patch.set_alpha(0.0)
    ax.patch.set_alpha(0.0)

    labels = [
        "India (Tier 1)",
        "China (Tier 3)",
        "Indonesia (Tier 1)",
        "Pakistan (Tier 1)",
        "Bangladesh (Tier 1)",
        "Thailand (Tier 2)",
        "Vietnam (Tier 2)",
        "Philippines (Tier 2)",
    ]
    vals = [88.14, 60.86, 14.50, 10.26, 8.43, 5.14, 4.30, 4.11]
    colors = [
        "#FF7315",
        "#001242",
        "#FF7315",
        "#FF7315",
        "#FF7315",
        "#4E608C",
        "#4E608C",
        "#4E608C",
    ]
    y = np.arange(len(labels))
    bars = ax.barh(y, vals, height=0.58, color=colors, edgecolor="none")
    ax.invert_yaxis()
    ax.set_xlim(0, 108)
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=10, fontweight="semibold", color="#001242")
    ax.xaxis.set_visible(False)
    for sp in ("top", "right", "bottom"):
        ax.spines[sp].set_visible(False)
    ax.spines["left"].set_color("#001242")
    ax.spines["left"].set_linewidth(1.5)
    ax.tick_params(axis="y", length=0, pad=8)

    for bar, v, col in zip(bars, vals, colors):
        tcol = "#FF7315" if col == "#FF7315" else "#001242"
        ax.text(
            bar.get_width() + 1.5,
            bar.get_y() + bar.get_height() / 2,
            f"{v:.2f}M",
            va="center",
            ha="left",
            fontsize=10.5,
            fontweight="bold",
            color=tcol,
        )

    ax.set_title(
        "Top APAC Blind + MSVI Markets (Millions · GBD 2020)",
        loc="left",
        fontsize=10.5,
        fontweight="bold",
        color="#001242",
        pad=10,
    )
    plt.tight_layout(pad=0.5)
    out = CHARTS_DIR / "chart_apac_markets.png"
    fig.savefig(out, dpi=220, transparent=True)
    plt.close(fig)
    print(f"Wrote chart: {out.name}")


def chart_bb2_actuators_dark() -> None:
    """High-contrast white + Bridge Orange chart built for the Deep Midnight Navy Slide 14."""
    fig, ax = plt.subplots(figsize=(6.8, 3.2), dpi=220)
    fig.patch.set_alpha(0.0)
    ax.patch.set_alpha(0.0)

    labels = [
        "Conventional 40×25\n(1 piezo / dot)",
        "BB2 25-Head Concept\n(1 head / line)",
        "BB2 Comb-Bar Concept\n(1 pusher / line)",
        "BB2 Mini V0 Bench\n(6×1 · 36 pins)",
    ]
    vals = [6000, 101, 28, 5]
    colors = ["#7E8BB3", "#C7D2F0", "#FF9A52", "#FF7315"]
    y = np.arange(len(labels))

    bars = ax.barh(y, vals, height=0.52, color=colors)
    ax.set_xscale("log")
    ax.set_xlim(1, 200000)
    ax.invert_yaxis()
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=10, fontweight="semibold", color="#FFFFFF")
    ax.xaxis.set_visible(False)
    for sp in ("top", "right", "bottom"):
        ax.spines[sp].set_visible(False)
    ax.spines["left"].set_color("#FFFFFF")
    ax.spines["left"].set_linewidth(1.3)
    ax.tick_params(axis="y", length=0, pad=10)

    annots = ["6,000 actuators", "101  (−98.3%)", "28  (−99.5%)", "5  (Working Mini V0)"]
    for bar, txt, v in zip(bars, annots, vals):
        col = "#FF7315" if v <= 28 else "#FFFFFF"
        ax.text(
            bar.get_width() * 1.28,
            bar.get_y() + bar.get_height() / 2,
            txt,
            va="center",
            ha="left",
            fontsize=10.5,
            fontweight="bold",
            color=col,
        )

    plt.tight_layout(pad=0.45)
    out = CHARTS_DIR / "chart_bb2_actuators.png"
    fig.savefig(out, dpi=220, transparent=True)
    plt.close(fig)
    print(f"Wrote chart: {out.name}")


def main() -> None:
    make_grid_png(GRIDS_DIR / "grid_light.png", (0, 18, 66, 15), step=38)
    make_grid_png(GRIDS_DIR / "grid_navy.png", (255, 255, 255, 18), step=38)
    make_grid_png(GRIDS_DIR / "grid_orange.png", (0, 18, 66, 22), step=38)
    make_patchwork_grid_png(GRIDS_DIR / "grid_orange_patchwork.png", (0, 18, 66, 26), (255, 255, 255, 18), step=34)
    make_patchwork_grid_png(GRIDS_DIR / "grid_navy_patchwork.png", (255, 255, 255, 22), (255, 115, 21, 14), step=34)
    make_patchwork_grid_png(GRIDS_DIR / "grid_light_patchwork.png", (0, 18, 66, 17), (242, 110, 30, 11), step=34)

    make_braille_motif_png(DECOR_DIR / "braille_matrix_navy.png", (0, 18, 66, 36), (0, 18, 66, 16), (255, 115, 21, 95))
    make_braille_motif_png(DECOR_DIR / "braille_matrix_white.png", (255, 255, 255, 48), (255, 255, 255, 20), (255, 115, 21, 185))
    make_braille_motif_png(DECOR_DIR / "braille_matrix_orange.png", (0, 18, 66, 48), (255, 255, 255, 45), (255, 255, 255, 160))

    chart_class30_cost()
    chart_buy_to_give_3yr()
    chart_apac_markets()
    chart_bb2_actuators_dark()


if __name__ == "__main__":
    main()
