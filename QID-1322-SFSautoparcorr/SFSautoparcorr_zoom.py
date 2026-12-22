"""Statistics of Financial Markets, sixth edition, Chapter 14. DAX, 2026-12-22."""

from pathlib import Path
from urllib.request import urlopen
import sys
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Rectangle

URL = "https://raw.githubusercontent.com/achl0902-web/back-testing/1299711f0c0449f0dd10d70bc22285e90e72384e/qld/data/macro/Y_GDAXI.csv"
BLUE, RED = "#0B4574", "#D9374C"
FONT = (
    "Helvetica Neue"
    if any(f.name == "Helvetica Neue" for f in font_manager.fontManager.ttflist)
    else "DejaVu Sans"
)
plt.rcParams.update(
    {
        "font.family": FONT,
        "font.size": 18,
        "mathtext.fontset": "stix",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "pdf.fonttype": 42,
    }
)


def sample(path=None):
    raw = Path(path).read_text() if path else urlopen(URL, timeout=30).read().decode()
    data = np.loadtxt(
        [s for s in raw.splitlines() if "2005-01-03" <= s[:10] <= "2026-12-21"],
        dtype=str,
        delimiter=",",
    )
    dates = data[:, 0].astype("datetime64[D]")
    p = data[:, 1].astype(float)
    assert len(p) == 5580 and np.all(p > 0) and np.all(np.diff(dates).astype(int) > 0)
    return dates, p


def draw(fig, dates, p):
    x = abs(100 * np.diff(np.log(p[dates >= np.datetime64("2018-01-02")])))
    u, v = x[:-20], x[20:]
    assert len(u) == 2258
    for i, lim in enumerate([3, 1]):
        ax = fig.add_axes([0.112 + i * 0.505, 0.198, 0.315, 0.687])
        keep = (u <= lim) & (v <= lim)
        assert keep.sum() == [2146, 1157][i]
        ax.scatter(u[keep], v[keep], s=11, alpha=0.52, lw=0, color=RED)
        ticks = np.linspace(0, lim, 4 if i == 0 else 5)
        ax.set(
            xlim=(0, lim),
            ylim=(0, lim),
            xticks=ticks,
            yticks=ticks,
            xlabel=r"$|r_{t-20}|$ (%)",
            ylabel=r"$|r_t|$ (%)",
        )
        ax.set_title(f"{keep.sum():,} pairs", fontsize=20, pad=8)
        if i == 0:
            ax.add_patch(
                Rectangle((0, 0), 1, 1, fill=False, ec=BLUE, lw=2.3, clip_on=False)
            )


if __name__ == "__main__":
    fig = plt.figure(figsize=(12.5, 5.5))
    draw(fig, *sample(sys.argv[1] if len(sys.argv) > 1 else None))
    for ext in (".pdf", ".png"):
        fig.savefig(Path(__file__).with_suffix(ext), transparent=True, dpi=180)
