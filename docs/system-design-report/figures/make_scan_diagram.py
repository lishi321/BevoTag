"""Draw Figure 3 of the System Design Report: one 5 GHz scan at point 1.5T2 on EER Level 1.

Inputs (repo paths):
  Experiments/Analysis/data/1-5T2.csv              survey capture; scan 2 of 16 is plotted
  Experiments/Analysis/ap_lists/waps-eer.csv       AP names, base MACs, and plan-sheet (x, y) in ft
  Experiments/Campus_Map/collector/buildings/EER/floors/1.png   Level 1 plan, 7.8125 px/ft

The particle estimate comes from the team's analysis software, which is not in the repo. Its
centroid, (162.0, 245.1) ft, was read off that software's plot of this scan, and it lies 4.1 ft
from the true position, as the report states.

Run from the repo root:  py -3 docs/system-design-report/figures/make_scan_diagram.py
"""
import csv
import json
import pathlib
import re

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[3]
CAPTURE = ROOT / "Experiments/Analysis/data/1-5T2.csv"
AP_LIST = ROOT / "Experiments/Analysis/ap_lists/waps-eer.csv"
PLAN = ROOT / "Experiments/Campus_Map/collector/buildings/EER/floors/1.png"
OUT = pathlib.Path(__file__).with_name("scan-diagram-1-5T2.png")

PX_PER_FT = 7.8125            # 250 dpi plan at 1/32 in = 1 ft
SCAN_INDEX = 1                # scan 2 of 16
ESTIMATE = (162.0, 245.1)     # particle-estimate centroid from the analysis software
X_RANGE = (55.0, 215.0)       # plan-sheet ft shown in the figure
Y_RANGE = (165.0, 332.0)


def load_aps():
    aps = {}
    with open(AP_LIST, newline="", encoding="utf-8") as f:
        for row in csv.reader(f):
            if len(row) < 4:
                continue
            nums = re.findall(r"-?\d+(?:\.\d+)?", row[3])
            if len(nums) < 2:
                continue
            aps[row[1].strip().lower()[:14]] = (row[0].strip(), float(nums[0]), float(nums[1]))
    return aps


def load_scan():
    with open(CAPTURE, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    truth = (float(rows[0]["x_ft"]), float(rows[0]["y_ft"]))
    scans = [json.loads(r["line"]) for r in rows if r["dir"] == "in" and '"aps"' in r["line"]]
    return truth, scans[SCAN_INDEX]


def main():
    aps = load_aps()
    truth, scan = load_scan()

    # Strongest 5 GHz RSSI of each positioned AP (one AP broadcasts several BSSIDs).
    rssi5 = {}
    for rec in scan["aps"]:
        key = rec["bssid"].lower()[:14]
        if key in aps and rec["ch"] > 14:
            rssi5[key] = max(rssi5.get(key, -999), rec["rssi"])
    ranked = sorted(rssi5, key=lambda k: -rssi5[k])[:6]

    plt.rcParams.update({"font.family": "serif", "font.serif": ["Times New Roman", "Times"],
                         "font.size": 10.5, "mathtext.fontset": "stix"})
    fig, ax = plt.subplots(figsize=(5.6, 5.85))

    plan = Image.open(PLAN).convert("L")
    x0, x1 = X_RANGE
    y0, y1 = Y_RANGE
    crop = plan.crop(tuple(int(v * PX_PER_FT) for v in (x0, y0, x1, y1)))
    ax.imshow(np.asarray(crop), cmap="gray", vmin=0, vmax=255, alpha=0.32,
              extent=(x0, x1, y1, y0), interpolation="lanczos", zorder=0)

    for key, (name, x, y) in aps.items():
        if not (x0 <= x <= x1 and y0 <= y <= y1) or key in ranked:
            continue
        if key in rssi5:
            ax.plot(x, y, "o", ms=6, color="#1f4e9c", zorder=2)
        else:
            ax.plot(x, y, "o", ms=6, mfc="white", mec="#555555", mew=1.1, zorder=2)

    # Label offsets (ft) keep each RSSI label clear of the markers and of the other labels.
    offsets = [(4, 5), (-4, 5), (-4, -4), (4, -4), (-4, -5), (4, -4)]
    for rank, key in enumerate(ranked, start=1):
        _, x, y = aps[key]
        ax.plot(x, y, "o", ms=15, color="#1f4e9c", mec="white", mew=1.0, zorder=4)
        ax.text(x, y, str(rank), color="white", fontsize=10, fontweight="bold",
                ha="center", va="center", zorder=5)
        dx, dy = offsets[rank - 1]
        ax.text(x + dx, y + dy, f"−{-rssi5[key]} dBm", fontsize=10,
                ha="left" if dx > 0 else "right", va="center", zorder=5,
                bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.9))

    ax.plot(*truth, marker="X", ms=11, color="black", mec="white", mew=0.8, zorder=6)
    ax.plot(*ESTIMATE, marker="D", ms=8, color="#1a8a3a", mec="white", mew=0.8, zorder=6)
    err = np.hypot(ESTIMATE[0] - truth[0], ESTIMATE[1] - truth[1])

    # 20-ft scale bar in the lower-right corner.
    sx, sy = x1 - 30, y1 - 6
    ax.plot([sx, sx + 20], [sy, sy], color="black", lw=2, solid_capstyle="butt", zorder=6)
    ax.text(sx + 10, sy - 2.5, "20 ft", ha="center", va="bottom", fontsize=10, zorder=6)

    ax.set_xlim(x0, x1)
    ax.set_ylim(y1, y0)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])

    handles = [
        Line2D([], [], marker="o", ls="", ms=11, color="#1f4e9c", label="Six strongest APs, 1 = strongest, with RSSI"),
        Line2D([], [], marker="o", ls="", ms=6, color="#1f4e9c", label="Other APs detected at 5 GHz"),
        Line2D([], [], marker="o", ls="", ms=6, mfc="white", mec="#555555", label="APs not detected at 5 GHz"),
        Line2D([], [], marker="D", ls="", ms=7, color="#1a8a3a", label=f"Particle estimate ({err:.1f} ft from true position)"),
        Line2D([], [], marker="X", ls="", ms=9, color="black", label="True position"),
    ]
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, -0.01), ncol=2,
              frameon=False, fontsize=9.5, handletextpad=0.4, columnspacing=1.2)
    fig.tight_layout(pad=0.2)
    fig.savefig(OUT, dpi=300)
    print(f"wrote {OUT}; estimate error {err:.2f} ft; ranked:",
          [(aps[k][0].rsplit('-', 3)[0][-6:], rssi5[k]) for k in ranked])


if __name__ == "__main__":
    main()
