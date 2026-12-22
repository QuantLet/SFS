"""Statistics of Financial Markets, sixth edition, Chapter 14 (2026-12-22)."""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import font_manager

OUT = Path(__file__).resolve().parent
BLUE, RED = "#0B4574", "#D9374C"
FONT = (
    "Helvetica Neue"
    if any(f.name == "Helvetica Neue" for f in font_manager.fontManager.ttflist)
    else "DejaVu Sans"
)
plt.rcParams.update(
    {
        "font.family": FONT,
        "font.size": 19,
        "mathtext.fontset": "stix",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "pdf.fonttype": 42,
    }
)


def save(fig, name):
    for ext in ("png", "pdf"):
        fig.savefig(
            OUT / f"{name}.{ext}",
            dpi=180,
            transparent=True,
            metadata={"Creator": "QuantLet"},
        )
    plt.close(fig)


def load_dax(path=None):
    """Yahoo Finance ^GDAXI adjusted closes from a fixed public snapshot or local date,value CSV."""
    from urllib.request import urlopen
    import csv

    source = (
        "https://raw.githubusercontent.com/achl0902-web/back-testing/"
        "1299711f0c0449f0dd10d70bc22285e90e72384e/qld/data/macro/Y_GDAXI.csv"
    )
    if path:
        raw = Path(path).read_text(encoding="utf-8-sig")
    else:
        with urlopen(source, timeout=30) as response:
            raw = response.read().decode("utf-8-sig")
    rows = [
        (day, float(value))
        for day, value in csv.reader(raw.splitlines())
        if "2018-01-02" <= day <= "2026-12-21"
    ]
    dates = np.array([day for day, _ in rows], dtype="datetime64[D]")
    prices = np.array([price for _, price in rows])
    if (
        len(prices) != 2279
        or np.any(np.diff(dates).astype(int) <= 0)
        or not np.all(np.isfinite(prices) & (prices > 0))
        or str(dates[0]) != "2018-01-02"
        or str(dates[-1]) != "2026-12-21"
    ):
        raise ValueError("Check the daily DAX sample and dates.")
    return dates[1:], 100 * np.diff(np.log(prices))


def acf(x):
    """Sample ACF at lags 1 to 100 with a common denominator."""
    z = x - x.mean()
    return np.array([z[:-k] @ z[k:] / (z @ z) for k in range(1, 101)])


def lag_plot(fig, boxes, r):
    for j, (x, c) in enumerate([(r, BLUE), (abs(r), RED)]):
        ax = fig.add_axes(boxes[j])
        ticks = [0, 3, 6, 9, 12] if j else [-12, -6, 0, 6, 12]
        bounds = (0, 14) if j else (-14, 14)
        ax.scatter(
            x[:-20], x[20:], s=9, alpha=0.36, linewidths=0, color=c, rasterized=True
        )
        ax.set(
            xticks=ticks,
            yticks=ticks,
            xlim=bounds,
            ylim=bounds,
            xlabel=[r"$r_{t-20}$ (%)", r"$|r_{t-20}|$ (%)"][j],
            ylabel=[r"$r_t$ (%)", r"$|r_t|$ (%)"][j],
        )
        ax.set_title(r"$\widehat{\rho}(20)=" + f"{acf(x)[19]:.3f}$", fontsize=23, pad=8)


def panel(ax, x, c):
    ax.axhline(0, color="black", lw=1)
    ax.vlines(np.arange(1, 101), 0, acf(x), color=c, lw=2.8)
    ax.set(
        xlim=(0, 101),
        ylim=(-0.1, 0.36),
        yticks=[-0.1, 0, 0.1, 0.2, 0.3],
        xticks=[1, 20, 40, 60, 80, 100],
    )
    ax.spines["bottom"].set_visible(False)


def stacked(fig, r, top=0.975, height=0.25, step=0.29):
    for j, (x, label, c) in enumerate(
        [(r, "$r_t$", BLUE), (abs(r), "$|r_t|$", RED), (r**2, "$r_t^2$", RED)]
    ):
        ax = fig.add_axes([0.16, top - height - j * step, 0.819, height])
        panel(ax, x, c)
        ax.set_ylabel(label, rotation=0, labelpad=26, fontsize=26, va="center")
        ax.tick_params(labelsize=15, pad=2)
        if j < 2:
            ax.tick_params(bottom=False, labelbottom=False)
        else:
            ax.set_xlabel(r"Lag $k$ (trading days)", fontsize=18)


if __name__ == "__main__":
    import sys

    dates, r = load_dax(sys.argv[1] if len(sys.argv) > 1 else None)
    fig = plt.figure(figsize=(12, 5))
    lag_plot(fig, [[0.096, 0.2, 0.37, 0.66], [0.596, 0.2, 0.37, 0.66]], r)
    save(fig, "DAX_lag20")
    fig = plt.figure(figsize=(12, 8))
    stacked(fig, r)
    save(fig, "DAX_ACFs")
    for x, name, c in [
        (r, "returns", BLUE),
        (abs(r), "absolute", RED),
        (r**2, "squared", RED),
    ]:
        fig = plt.figure(figsize=(12, 4))
        ax = fig.add_axes([0.105, 0.22, 0.87, 0.735])
        panel(ax, x, c)
        ax.set(xlabel=r"Lag $k$ (trading days)", ylabel=r"$\hat{\rho}(k)$")
        save(fig, "DAX_" + name)
    np.savetxt(
        OUT / "DAX_ACFs.csv",
        np.column_stack([np.arange(1, 101), acf(r), acf(abs(r)), acf(r**2)]),
        fmt=["%d"] + ["%.12f"] * 3,
        delimiter=",",
        header="lag,returns,absolute,squared",
        comments="",
    )
