from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import numpy as np

OUT_DIR = Path(r"c:\Projects\braile_bridge\APICTA_Championship_Package\_build\assets_transparent\charts")
OUT_DIR.mkdir(parents=True, exist_ok=True)

NAVY = "#001242"
NAVY_MID = "#0A2463"
NAVY_ICE = "#AFC4FA"
ORANGE = "#FF7315"
CREAM = "#FAF6F0"
PAPER = "#FFFDF9"
SLATE = "#64748B"
BORDER = "#D9D2C5"
TEXT = "#111111"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Segoe UI", "Arial", "DejaVu Sans"],
    "axes.edgecolor": BORDER,
    "axes.linewidth": 0.9,
    "text.color": TEXT,
    "text.parse_math": False,
    "xtick.color": NAVY,
    "ytick.color": NAVY,
})


def chart_cost_comparison():
    fig, ax = plt.subplots(figsize=(9.2, 4.9), dpi=300)
    fig.patch.set_alpha(0.0)
    ax.patch.set_alpha(0.0)

    labels = [
        "BrailleBridge 1\n(Parts BOM)",
        "BrailleBridge 1\n(List Price)",
        "Orbit Writer\n(+ Phone Req.)",
        "Orbit Reader 20\n(20-Cell)",
        "Perkins Classic\n(Paper Brailler)",
        "Perkins SMART\n(Single-Student)",
        "Mantis Q40\n(40-Cell)",
        "40-Cell Piezo\n($4,000–$6,000)",
    ]
    y = np.arange(len(labels))
    values = [12, 30, 149, 799, 810, 1895, 1995, 5000]
    colors = [ORANGE, ORANGE, "#94A3B8", "#64748B", "#475569", NAVY_MID, NAVY_MID, NAVY]

    ax.barh(y[:-1], values[:-1], height=0.62, color=colors[:-1], edgecolor="none", zorder=3)
    ax.barh(y[-1], 4000, height=0.62, color=NAVY, zorder=3)
    ax.barh(y[-1], 2000, left=4000, height=0.62, color=NAVY_ICE, hatch="///", edgecolor=NAVY, linewidth=0.8, zorder=3)

    ax.invert_yaxis()
    ax.set_xlim(0, 7400)
    ax.xaxis.set_major_formatter(ticker.FuncFormatter(lambda v, _: f"${int(v):,}"))
    ax.grid(axis="x", linestyle="--", linewidth=0.6, color="#E2DDD3", zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    val_labels = [
        "~$12 (BOM)",
        "$30 (63× cheaper vs. SMART)",
        "$149 (+ phone)",
        "$799",
        "$810 (paper only)",
        "$1,895",
        "$1,995",
        "$4,000–$6,000",
    ]
    x_positions = [12, 30, 149, 799, 810, 1895, 1995, 6000]
    for idx, (xp, txt) in enumerate(zip(x_positions, val_labels)):
        weight = "bold" if idx in (0, 1, 5, 7) else "semibold"
        col = ORANGE if idx in (0, 1) else NAVY
        ax.text(xp + 95, y[idx], txt, va="center", ha="left", fontsize=9.5, fontweight=weight, color=col)

    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=9.5, fontweight="semibold")
    ax.set_xlabel("Unit Retail / BOM Price (USD)", fontsize=10, fontweight="bold", color=NAVY, labelpad=8)
    ax.set_title("Hardware Cost Benchmark: BrailleBridge 1 vs. Commercial Assistive Tech",
                 fontsize=12.5, fontweight="bold", color=NAVY, loc="left", pad=14)
    fig.text(0.01, -0.02, "Sources: BrailleBridge BOM & Business Model (2026); published list prices (Perkins, Orbit Research, APH, RNIB/piezo benchmarks).",
             fontsize=7.8, color=SLATE)

    plt.tight_layout()
    fig.savefig(OUT_DIR / "chart_cost_comparison.png", dpi=300, bbox_inches="tight", pad_inches=0.18, transparent=True)
    plt.close(fig)


def chart_class30_cost():
    fig, ax = plt.subplots(figsize=(8.6, 4.6), dpi=300)
    fig.patch.set_alpha(0.0)
    ax.patch.set_alpha(0.0)

    categories = [
        "BB1 Parts BOM\n(30 Units)",
        "BB1 List Price\n(30 Units)",
        "Orbit Writer\n(+ 30 Phones Req.)",
        "Perkins Classic\n(30 Paper Units)",
        "Perkins SMART\n(30 × $1,895)",
    ]
    costs = [360, 900, 4470, 24300, 56850]
    colors = [ORANGE, ORANGE, "#94A3B8", "#475569", NAVY]

    x = np.arange(len(categories))
    bars = ax.bar(x, costs, width=0.55, color=colors, zorder=3)

    ax.set_ylim(0, 68000)
    ax.yaxis.set_major_formatter(ticker.FuncFormatter(lambda v, _: f"${int(v):,}"))
    ax.grid(axis="y", linestyle="--", linewidth=0.6, color="#E2DDD3", zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    annotations = [
        "~$360",
        "$900\n(63× lower)",
        "$4,470\n(+ 30 phones)",
        "$24,300\n(No live digital)",
        "$56,850\n(No multi-class view)",
    ]
    for idx, (bar, note) in enumerate(zip(bars, annotations)):
        h = bar.get_height()
        col = ORANGE if idx in (0, 1) else NAVY
        ax.text(bar.get_x() + bar.get_width() / 2, h + 1300, note,
                ha="center", va="bottom", fontsize=9.2, fontweight="bold", color=col)

    ax.set_xticks(x)
    ax.set_xticklabels(categories, fontsize=9.2, fontweight="semibold")
    ax.set_ylabel("Total Classroom Equipment Cost (USD)", fontsize=10, fontweight="bold", color=NAVY, labelpad=8)
    ax.set_title("30-Student Exam Hall Equipment Cost Comparison",
                 fontsize=12.5, fontweight="bold", color=NAVY, loc="left", pad=14)
    fig.text(0.01, -0.02, "Note: Excludes 1 teacher laptop/tablet. BB1 School Pack (25 units @ $675 + 5 units @ $150 = $825) lowers list total further.",
             fontsize=7.8, color=SLATE)

    plt.tight_layout()
    fig.savefig(OUT_DIR / "chart_class30_cost.png", dpi=300, bbox_inches="tight", pad_inches=0.18, transparent=True)
    plt.close(fig)


def chart_buy_to_give_3yr():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.5), dpi=300, gridspec_kw={"width_ratios": [1.25, 1.0]})
    fig.patch.set_alpha(0.0)
    ax1.patch.set_alpha(0.0)
    ax2.patch.set_alpha(0.0)

    years = ["Year 1", "Year 2", "Year 3"]
    sold = [500, 2000, 5000]
    free = [236, 945, 2362]
    impact_cum = [4725, 23625, 70875]

    x = np.arange(len(years))
    w = 0.35
    b1 = ax1.bar(x - w / 2, sold, width=w, color=NAVY, label="Paid Sold (7,500 Total)", zorder=3)
    b2 = ax1.bar(x + w / 2, free, width=w, color=ORANGE, label="Free Rural Funded (3,543 Total)", zorder=3)

    ax1.set_ylim(0, 6200)
    ax1.yaxis.set_major_formatter(ticker.FuncFormatter(lambda v, _: f"{int(v):,}"))
    ax1.grid(axis="y", linestyle="--", linewidth=0.6, color="#E2DDD3", zorder=0)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    for bar in b1:
        h = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width() / 2, h + 130, f"{h:,}", ha="center", va="bottom",
                 fontsize=9.5, fontweight="bold", color=NAVY)
    for bar in b2:
        h = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width() / 2, h + 130, f"{h:,}", ha="center", va="bottom",
                 fontsize=9.5, fontweight="bold", color=ORANGE)
    ax1.set_xticks(x)
    ax1.set_xticklabels(years, fontsize=9.8, fontweight="bold")
    ax1.set_ylabel("Annual Units", fontsize=9.8, fontweight="bold", color=NAVY)
    ax1.set_title("Annual Paid vs. Free Rural Units", fontsize=11.0, fontweight="bold", color=NAVY, loc="left", pad=10)
    ax1.legend(loc="upper left", frameon=True, facecolor=CREAM, edgecolor=BORDER, fontsize=8.5)

    # Right panel: Cumulative Rural Impact Fund
    ax2.fill_between(x, impact_cum, color=NAVY_ICE, alpha=0.35, zorder=2)
    ax2.plot(x, impact_cum, color=NAVY_MID, marker="o", markersize=8.5, linewidth=2.6, zorder=4)
    ax2.set_ylim(0, 86000)
    ax2.set_xlim(-0.35, 2.35)
    ax2.yaxis.set_major_formatter(ticker.FuncFormatter(lambda v, _: f"${int(v):,}"))
    ax2.grid(axis="y", linestyle="--", linewidth=0.6, color="#E2DDD3", zorder=0)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    label_offsets = [(0, 14), (-28, 12), (-14, 12)]
    for idx, (xi, yi) in enumerate(zip(x, impact_cum)):
        dx, dy = label_offsets[idx]
        ax2.annotate(f"${yi:,}", (xi, yi), xytext=(dx, dy), textcoords="offset points",
                     ha="center", fontsize=9.5, fontweight="bold", color=NAVY, zorder=10,
                     bbox=dict(boxstyle="round,pad=0.25", facecolor=CREAM, edgecolor=ORANGE if idx == 2 else BORDER, linewidth=1.0))

    ax2.set_xticks(x)
    ax2.set_xticklabels(years, fontsize=9.8, fontweight="bold")
    ax2.set_ylabel("Cumulative Impact Fund (USD)", fontsize=9.8, fontweight="bold", color=NAVY)
    ax2.set_title("Cumulative Rural Impact Fund", fontsize=11.0, fontweight="bold", color=NAVY, loc="left", pad=10)

    fig.suptitle("3-Year Buy-to-Give Scale & Impact ($28.50 Avg Realized Price)",
                 fontsize=12.6, fontweight="bold", color=NAVY, x=0.02, ha="left", y=1.02)
    fig.text(0.02, -0.03, "Source: BrailleBridge Business Model (70% of surplus -> Impact Fund; $20/unit landed rural delivery + training).",
             fontsize=7.8, color=SLATE)

    plt.tight_layout()
    fig.savefig(OUT_DIR / "chart_buy_to_give_3yr.png", dpi=300, bbox_inches="tight", pad_inches=0.18, transparent=True)
    plt.close(fig)


def chart_bb2_actuators():
    fig, ax = plt.subplots(figsize=(8.6, 4.4), dpi=300)
    fig.patch.set_alpha(0.0)
    ax.patch.set_alpha(0.0)

    archs = [
        "Conventional 40×25\n(1 Actuator / Dot)",
        "BB2 Concept: 25-Head\n(1 Head / Line, 40×25)",
        "BB2 Concept: Comb-Bar\n(1 Pusher / Line, 40×25)",
        "BB2 Built Mini V0\n(6×1 Desk Prototype)",
    ]
    counts = [6000, 101, 28, 5]
    colors = ["#475569", NAVY_MID, NAVY, ORANGE]

    y = np.arange(len(archs))
    bars = ax.barh(y, counts, height=0.58, color=colors, zorder=3)
    ax.invert_yaxis()
    ax.set_xscale("log")
    ax.set_xlim(1, 45000)
    ax.set_xticks([1, 10, 100, 1000, 6000])
    ax.set_xticklabels(["1", "10", "100", "1,000", "6,000"])
    ax.xaxis.set_minor_formatter(ticker.NullFormatter())
    ax.grid(axis="x", which="major", linestyle="--", linewidth=0.6, color="#E2DDD3", zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    notes = [
        "6,000 actuators (Baseline)",
        "101 actuators (59× fewer)",
        "28 actuators (214× fewer, ~3 min page)",
        "5 actuators (36 passive pins, 1,200× vs 6,000)",
    ]
    for idx, (bar, note) in enumerate(zip(bars, notes)):
        w = bar.get_width()
        col = ORANGE if idx == 3 else NAVY
        ax.text(w * 1.18, bar.get_y() + bar.get_height() / 2, note,
                va="center", ha="left", fontsize=9.2, fontweight="bold", color=col)

    ax.set_yticks(y)
    ax.set_yticklabels(archs, fontsize=9.3, fontweight="semibold")
    ax.set_xlabel("Total Actuators Required (Log Scale)", fontsize=10, fontweight="bold", color=NAVY, labelpad=8)
    ax.set_title("BrailleBridge 2 Architecture: Decoupling Actuator Count from Dot Count",
                 fontsize=12.0, fontweight="bold", color=NAVY, loc="left", pad=14)
    fig.text(0.01, -0.02, "Note: Mini V0 (5 actuators / 36 pins) is a built 3.6× bench prototype; 40×25 comb-bar & 25-head figures are R&D scaling models.",
             fontsize=7.8, color=SLATE)

    plt.tight_layout()
    fig.savefig(OUT_DIR / "chart_bb2_actuators.png", dpi=300, bbox_inches="tight", pad_inches=0.18, transparent=True)
    plt.close(fig)


if __name__ == "__main__":
    chart_cost_comparison()
    chart_class30_cost()
    chart_buy_to_give_3yr()
    chart_bb2_actuators()
    print("Generated 4 charts in", OUT_DIR)
