#!/usr/bin/env python3
"""Rebuild every SVG figure in "The Pro Enough Guide to Python".

Run from the repo root:
  uv run --no-project --with numpy --with matplotlib python figures/make_figures.py

The benchmark numbers in fig03, fig04 and fig06 were measured on an Apple
silicon Mac (18 cores) with CPython 3.15.2 using code/bench_numpy.py,
code/bench_concurrency.py and the tallyho timings in Section 27. Re-run those
scripts and paste your own numbers in if you want your machine's results.
"""

import re
from collections import Counter
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

HERE = Path(__file__).resolve().parent
LOG = HERE.parent / "code" / "data" / "access.log"
BLUE, RED, GREEN, INK, GREY, AMBER = "#2563eb", "#dc2626", "#16a34a", "#0f172a", "#94a3b8", "#d97706"
plt.rcParams.update({
    "svg.fonttype": "none", "font.size": 11, "axes.labelsize": 11,
    "axes.edgecolor": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
    "axes.spines.top": False, "axes.spines.right": False, "figure.facecolor": "white",
    "legend.frameon": False, "lines.linewidth": 2,
})


def save(fig, name):
    fig.tight_layout()
    fig.savefig(HERE / f"{name}.svg", format="svg")
    plt.close(fig)
    print("wrote", name)


def box(ax, x, y, w, h, text, color, mono=True):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc="white", ec=color, lw=2))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", color=INK,
            family="monospace" if mono else None, fontsize=10.5)


def arrow(ax, start, end, color=INK):
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=14, color=color, lw=1.6))


# 1. Names are labels on objects ---------------------------------------------
def fig_names():
    fig, axs = plt.subplots(1, 2, figsize=(6.5, 2.9))
    for ax in axs:
        ax.set_xlim(0, 10); ax.set_ylim(0, 6); ax.axis("off")
    # left: a = [1, 2]; b = a
    ax = axs[0]
    ax.text(5, 5.6, "a = [1, 2]\nb = a\nb.append(3)", ha="center", va="top", family="monospace", fontsize=10)
    box(ax, 0.3, 2.6, 1.4, 0.8, "a", BLUE); box(ax, 0.3, 0.9, 1.4, 0.8, "b", BLUE)
    box(ax, 4.6, 1.6, 4.6, 1.0, "list [1, 2, 3]", GREEN)
    arrow(ax, (1.7, 3.0), (4.6, 2.3)); arrow(ax, (1.7, 1.3), (4.6, 1.9))
    ax.text(5, 0.4, "one object, two names", ha="center", color=INK, fontsize=10, style="italic")
    # right: x = 5; y = x; y = y + 1
    ax = axs[1]
    ax.text(5, 5.6, "x = 5\ny = x\ny = y + 1", ha="center", va="top", family="monospace", fontsize=10)
    box(ax, 0.3, 2.6, 1.4, 0.8, "x", BLUE); box(ax, 0.3, 0.9, 1.4, 0.8, "y", BLUE)
    box(ax, 5.0, 2.5, 2.2, 0.9, "int 5", GREEN); box(ax, 5.0, 0.8, 2.2, 0.9, "int 6", GREEN)
    arrow(ax, (1.7, 3.0), (5.0, 2.95)); arrow(ax, (1.7, 1.3), (5.0, 1.25))
    ax.annotate("", xy=(5.0, 2.7), xytext=(1.7, 1.5),
                arrowprops=dict(arrowstyle="-", color=GREY, ls="--", lw=1.2))
    ax.text(5, 0.25, "ints can't change: y is re-pointed", ha="center", color=INK, fontsize=10, style="italic")
    save(fig, "fig01_names_objects")


# 2. Big-O growth ----------------------------------------------------------------
def fig_bigo():
    n = np.linspace(1, 64, 400)
    fig, ax = plt.subplots(figsize=(6.5, 3.4))
    for y, label, c in [
        (np.ones_like(n), "O(1): dict lookup", GREEN),
        (np.log2(n), "O(log n): bisect", BLUE),
        (n, "O(n): x in a_list", AMBER),
        (n * np.log2(n), "O(n log n): sorted()", RED),
        (n**2, "O(n²): nested loops", INK),
    ]:
        ax.plot(n, y, color=c, label=label)
    ax.set_ylim(0, 400); ax.set_xlim(1, 64)
    ax.set_xlabel("n (items of input)"); ax.set_ylabel("steps")
    ax.legend(loc="upper left", bbox_to_anchor=(1.01, 1.0), fontsize=9.5)
    save(fig, "fig02_bigo")


# 3. Loop vs numpy ---------------------------------------------------------------
def fig_numpy():
    labels = ["for loop", "sum(generator)", "numpy dot"]
    ms = [130.0, 131.1, 0.3]  # code/bench_numpy.py, best of 3
    fig, ax = plt.subplots(figsize=(6.5, 2.6))
    bars = ax.barh(labels, ms, color=[GREY, GREY, BLUE])
    ax.set_xscale("log"); ax.invert_yaxis()
    ax.set_xlabel("milliseconds for 5 million squares (log scale, shorter is better)")
    for b, v in zip(bars, ms):
        ax.text(v * 1.15, b.get_y() + b.get_height() / 2, f"{v:g} ms", va="center", fontsize=10)
    ax.set_xlim(0.1, 1000)
    save(fig, "fig03_numpy_vs_loop")


# 4. Threads vs processes, GIL vs free-threaded -------------------------------
def fig_concurrency():
    groups = ["sequential", "4 threads", "4 processes"]
    gil = [2.33, 2.33, 0.79]   # python3.15  (code/bench_concurrency.py)
    ft = [2.80, 0.76, 0.91]    # python3.15t
    x = np.arange(len(groups)); w = 0.36
    fig, ax = plt.subplots(figsize=(6.5, 3.0))
    b1 = ax.bar(x - w / 2, gil, w, color=GREY, label="standard build (GIL on)")
    b2 = ax.bar(x + w / 2, ft, w, color=BLUE, label="free-threaded build (GIL off)")
    for bars in (b1, b2):
        for b in bars:
            ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.05, f"{b.get_height():.2f}",
                    ha="center", fontsize=9.5)
    ax.set_xticks(x, groups); ax.set_ylabel("seconds (shorter is better)")
    ax.set_ylim(0, 3.3); ax.legend(fontsize=9.5)
    save(fig, "fig04_concurrency")


# 5. Requests per hour in the sample log ------------------------------------
def fig_hours():
    pat = re.compile(r':(\d\d):\d\d:\d\d [+-]\d{4}\] "[^"]*" (\d{3})')
    total, errors = Counter(), Counter()
    for line in LOG.read_text(encoding="utf-8").splitlines():
        m = pat.search(line)
        if m:
            h, status = int(m[1]), int(m[2])
            total[h] += 1
            errors[h] += status >= 500
    hours = np.arange(24)
    fig, ax = plt.subplots(figsize=(6.5, 3.0))
    ax.bar(hours, [total[h] for h in hours], color=BLUE, label="all requests")
    ax.bar(hours, [errors[h] for h in hours], color=RED, label="5xx server errors")
    ax.annotate("401s from one client\n(203.0.113.66)", xy=(3, total[3]), xytext=(4.6, 215),
                arrowprops=dict(arrowstyle="->", color=INK), fontsize=9.5)
    ax.set_xticks(range(0, 24, 3)); ax.set_xlabel("hour of day (UTC)"); ax.set_ylabel("requests")
    ax.set_ylim(0, 290)
    ax.legend(loc="upper right", fontsize=9.5)
    save(fig, "fig05_requests_by_hour")


# 6. tallyho speed-ups --------------------------------------------------------------
def fig_tallyho_speed():
    labels = ["v1: strptime\nfor every line", "v2: fast\ntimestamp parse", "v2: cache hit\n(SQLite)"]
    secs = [2.30, 1.15, 0.15]  # 522,400-line log, wall time incl. startup
    fig, ax = plt.subplots(figsize=(6.5, 2.7))
    bars = ax.bar(labels, secs, color=[GREY, BLUE, GREEN], width=0.55)
    for b, v in zip(bars, secs):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.05, f"{v:.2f} s", ha="center", fontsize=10)
    ax.set_ylabel("seconds for 522,400 lines"); ax.set_ylim(0, 2.7)
    save(fig, "fig06_tallyho_speed")


if __name__ == "__main__":
    fig_names()
    fig_bigo()
    fig_numpy()
    fig_concurrency()
    fig_hours()
    fig_tallyho_speed()
