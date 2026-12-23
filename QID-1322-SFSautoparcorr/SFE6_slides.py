"""Render the embedded transparent graphics for SFE6 chapter 14.
Run python SFE6_slides.py in the QuantLet folder. The optional --verify
compares the generated PDF bytes with the deck, excluding creation time.
"""

from pathlib import Path
import hashlib
import re
import argparse
import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.transforms import Affine2D
import SFSautoparcorr
import SFSautoparcorr_zoom

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "SFE6_figures"
LABEL = "SFSautoparcorr"
BLUE = "#0B4574"
# Slide number maps to figure DPI, font size, bottom margin and plot height in points.
LAYOUT = {3: (100, 19, 0, 640), 4: (100, 18, 92, 371), 6: (100, 19, 0, 640)}
REFERENCE = {
    3: "15a9fda091e18e266a32bdcecc4883e738799d10f815f5b7905fab2aced0757c",
    4: "cce529e25c7096d41f2089af644f04f37fd60eebbd076615fcde160f699e687f",
    6: "09ffc68bd40f93c06e977c13cb361d06ffe0ccb493efe842a99bacebeadd8388",
}
CAPTIONS = {4: ("Yahoo Finance   ^GDAXI     ·     02.01.2018 – 21.12.2026", 16, 6)}


def render(i):
    # The figure is inserted at 900 by 640 points. Keynote supplies the
    # editable equations, bullets and title in a separate layer.
    dpi, _, bottom, height = LAYOUT[i]
    fig = plt.figure(figsize=(900 / 72, 640 / 72), dpi=dpi)
    pt = Affine2D().scale(1 / 900, 1 / 640) + fig.transFigure
    source = ROOT / "GDAXI.csv"
    if not source.exists():
        source = None
    if i == 3:
        SFSautoparcorr.lag_plot(
            fig,
            [[0.092, 0.261, 0.366, 0.36], [0.602, 0.261, 0.366, 0.36]],
            SFSautoparcorr.load_dax(source)[1],
        )
    if i == 4:
        SFSautoparcorr_zoom.draw(fig, *SFSautoparcorr_zoom.sample(source))
    if i == 6:
        SFSautoparcorr.stacked(
            fig, SFSautoparcorr.load_dax(source)[1], top=0.695, height=0.145, step=0.167
        )

    if height != 640:
        for ax in fig.axes:
            x, y, w, h = ax.get_position().bounds
            ax.set_position([x, (bottom + height * y) / 640, w, height * h / 640])
    if i in CAPTIONS:
        text, size, x = CAPTIONS[i]
        fig.text(x, 20, text, size=size, va="center", transform=pt)
    title = fig.text(
        828, 20, LABEL, va="center", ha="right", size=18, color=BLUE, transform=pt
    )
    fig.canvas.draw()
    left = title.get_window_extent().transformed(pt.inverted()).x0
    logo = fig.add_axes([(left - 39) / 900, 6 / 640, 29 / 900, 29 / 640])
    logo.imshow(plt.imread(ROOT / "SFE6_QuantLet.png"))
    logo.axis("off")
    fig.add_artist(
        mpl.lines.Line2D([left, 828], [8, 8], transform=pt, color=BLUE, lw=0.8)
    )
    pdf = OUT / f"slide_{i:02}.pdf"
    fig.savefig(pdf, transparent=True, dpi=240)
    fig.savefig(pdf.with_suffix(".png"), transparent=True, dpi=144)
    plt.close(fig)
    content = re.sub(rb"/CreationDate \([^)]*\)", b"", pdf.read_bytes())
    return hashlib.sha256(content).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--verify", action="store_true", help="Require exact reference matches"
    )
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)

    failures = []
    for i, expected in REFERENCE.items():
        with mpl.rc_context({"font.size": LAYOUT[i][1]}):
            actual = render(i)
        if expected != actual:
            failures.append(i)
        print(i, "MATCH" if actual == expected else "DIFF", actual)
    if failures and args.verify:
        raise SystemExit(
            f"PDF differences on {failures}. Check fonts, input data and package versions."
        )


if __name__ == "__main__":
    main()
