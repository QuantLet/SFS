<div style="margin: 0; padding: 0; text-align: center; border: none;">
<a href="https://quantlet.com" target="_blank" style="text-decoration: none; border: none;">
<img src="https://github.com/StefanGam/test-repo/blob/main/quantlet_design.png?raw=true" alt="Header Image" width="100%" style="margin: 0; padding: 0; display: block; border: none;" />
</a>
</div>

## Reproduce the Keynote graphics for SFE6 Chapter 14

Run [SFE6_slides.py](SFE6_slides.py) from a checkout of this folder with the adjacent Python modules and [QuantLet logo](SFE6_QuantLet.png).

```bash
python3 SFE6_slides.py --verify
```

The script computes the plots and writes transparent PDF and PNG files in `SFE6_figures/`. Each PDF is the 900 × 640 point graphic layer, including its labels and footer. Keynote provides separate editable equations, bullets and slide titles. The standalone examples below have their own dimensions.

**Reference PDFs by Keynote navigator number** (the cover is slide 1, hidden slides are skipped)

[3](SFE6_reference/slide_03.pdf) · [4](SFE6_reference/slide_04.pdf) · [6](SFE6_reference/slide_06.pdf)

The code reads the [pinned daily DAX series](https://github.com/achl0902-web/back-testing/blob/1299711f0c0449f0dd10d70bc22285e90e72384e/qld/data/macro/Y_GDAXI.csv). For offline use, save that file here as `GDAXI.csv`.

The verification step compares SHA-256 digests with those of the PDFs embedded in the December 2026 four-market deck, excluding only the PDF creation date. It exits with an error on a difference. The reference files are for visual comparison and are never used as plot inputs.

Tested on macOS with Helvetica Neue, Python 3.13.9, NumPy 2.1.3 and Matplotlib 3.10.6. Different fonts or library versions can change the PDF digest. Omit `--verify` to generate the figures without enforcing identical bytes.

## SFE6 · Chapter 14

DAX lag plots at 20 trading days and sample autocorrelations of daily log returns, absolute returns and squared returns at lags 1 through 100.

Run `python SFSautoparcorr.py` with NumPy and Matplotlib. The script reads a [fixed Yahoo Finance ^GDAXI snapshot](https://github.com/achl0902-web/back-testing/blob/1299711f0c0449f0dd10d70bc22285e90e72384e/qld/data/macro/Y_GDAXI.csv) and uses 2,279 adjusted closes from 2 January 2018 through 21 December 2026. For offline use, pass the path to the downloaded CSV as the first argument. Each lag uses the full-sample mean and the same sum of squared deviations. [All 100 lags](DAX_ACFs.csv) are available as a CSV.

[![DAX_lag20](DAX_lag20.png)](DAX_lag20.pdf)

[![DAX_ACFs](DAX_ACFs.png)](DAX_ACFs.pdf)

The figures have transparent backgrounds. Click a figure for its PDF.



```
Name of QuantLet: SFSautoparcorr

Published in: Statistics of Financial Markets : Exercises and Solutions

Description: Reads data for DAX and FTSE 100 from 1 Jan to 31 Dec 2007, plots the autocorrelation function and the partial autocorrelation function for returns, squared returns and absolute returns for the two indexes. Performs Ljung-Box and ARCH test statistics.

Keywords: Ljung-Box, PACF, acf, partial, autocorrelation, arch, volatility, index, dax, ftse100, financial, returns, test, statistics, plot, graphical representation, data visualization

See also: SFSarch

Author: Lasse Groth

Submitted: Mon, September 26 2011 by Awdesch Melzer

Datafiles: FTSE_DAX.dat

Output: Ljung-Box and ARCH test statistics.

Example: 
- 1: 'ACF and PACF plots for DAX plain, squared and absolute returns.'
- 2: 'ACF and PACF plots for FTSE 100 plain, squared and absolute returns.'

```
<div align="center">
<img src="https://raw.githubusercontent.com/QuantLet/SFS/master/QID-1322-SFSautoparcorr/SFSautoparcorr_1-1.png" alt="Image" />
</div>

<div align="center">
<img src="https://raw.githubusercontent.com/QuantLet/SFS/master/QID-1322-SFSautoparcorr/SFSautoparcorr_2-1.png" alt="Image" />
</div>

## SFE6 · Absolute DAX returns at lag 20

Two views of absolute DAX log returns 20 trading days apart from January 2018 through 21 December 2026. The right panel enlarges the blue square in the left panel.

Run [`SFSautoparcorr_zoom.py`](SFSautoparcorr_zoom.py) with Python 3, NumPy and Matplotlib. The script reads a fixed Yahoo Finance ^GDAXI snapshot or accepts a local date,value CSV as its first argument. Select the transparent PNG below for the vector PDF.

[![Absolute DAX returns at lag 20](SFSautoparcorr_zoom.png)](SFSautoparcorr_zoom.pdf)
