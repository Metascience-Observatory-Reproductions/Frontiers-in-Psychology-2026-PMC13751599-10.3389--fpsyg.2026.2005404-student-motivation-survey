"""Figure 3 (means and 95% CIs of PET, IM, LE) compared with the two supplementary files.

Reads the published raster figure (sources/fpsyg-17-2005404-g003.webp, from the PMC Open Access
bucket), reads the plotted markers and error-bar caps off the image, recomputes the same
statistics from Dataset_1_Shanghai.csv and Dataset_2_Kazakhstan.csv, writes
figure_comparison.csv and overlays/figure_3_overlay.png.
"""
import csv
import math

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image  # noqa: E402
from scipy import stats  # noqa: E402

FIGURE = "sources/fpsyg-17-2005404-g003.webp"

# Axis calibration from the figure's own labelled gridlines (pixel rows of the image):
Y_TICK_HI, Y_PIX_HI = 3.8, 73.5    # gridline labelled 3.8 (rows 73-74)
Y_TICK_LO, Y_PIX_LO = 3.0, 462.5   # x axis line labelled 3.0 (rows 461-464)
TICKS = [3.0, 3.2, 3.4, 3.6, 3.8]

COLOURS = {"Shanghai": (43, 107, 176), "Kazakhstan": (214, 154, 45)}  # marker colours in the image
X_WINDOWS = {("Shanghai", "PET"): (205, 235), ("Kazakhstan", "PET"): (285, 312),
             ("Shanghai", "IM"): (425, 455), ("Kazakhstan", "IM"): (505, 530),
             ("Shanghai", "LE"): (645, 672), ("Kazakhstan", "LE"): (724, 750)}


def y_to_pix(v):
    return Y_PIX_LO + (v - Y_TICK_LO) * (Y_PIX_HI - Y_PIX_LO) / (Y_TICK_HI - Y_TICK_LO)


def pix_to_y(p):
    return Y_TICK_LO + (p - Y_PIX_LO) * (Y_TICK_HI - Y_TICK_LO) / (Y_PIX_HI - Y_PIX_LO)


def load(path):
    with open(path, newline="") as f:
        rows = list(csv.reader(f))
    return {c: np.array([float(r[i]) for r in rows[1:]]) for i, c in enumerate(rows[0])}


def composites(d):
    pet = [6 - d[c] if c in ("Q14_5", "Q14_6") else d[c] for c in (f"Q14_{j}" for j in range(1, 9))]
    return {"PET": np.mean(pet, axis=0),
            "IM": np.mean([d[f"Q15_{j}"] for j in range(1, 9)], axis=0),
            "LE": np.mean([d[f"Q16_{j}"] for j in range(1, 10)], axis=0)}


def mean_ci(x):
    n = len(x)
    h = stats.t.ppf(0.975, n - 1) * x.std(ddof=1) / math.sqrt(n)
    return x.mean(), x.mean() - h, x.mean() + h


def read_marker(img, colour, x0, x1):
    """Centre of the marker and the two cap rows of its error bar, in pixels."""
    m = np.abs(img[:, x0:x1].astype(int) - np.array(colour)).sum(axis=2) < 135
    m[:60] = False
    m[460:] = False
    cols = m.sum(axis=0)
    xc = x0 + int(np.argmax(cols))             # the error bar's vertical line
    ys = np.where(m[:, xc - x0])[0]
    top, bottom = ys.min() + 0.5, ys.max() - 0.5  # centres of the 2-pixel caps
    side = m[:, xc - x0 - 5]                     # a column through the marker, beside the bar
    inner = [y for y in np.where(side)[0] if top + 2 < y < bottom - 2]
    return xc, float(np.mean(inner)), top, bottom


def main():
    img = np.asarray(Image.open(FIGURE).convert("RGB"))
    files = {"Shanghai": composites(load("Dataset_1_Shanghai.csv")),
             "Kazakhstan": composites(load("Dataset_2_Kazakhstan.csv"))}
    rows, marks = [], []
    for (group, scale), (x0, x1) in X_WINDOWS.items():
        xc, yc, top, bottom = read_marker(img, COLOURS[group], x0, x1)
        mean, lo, hi = mean_ci(files[group][scale])
        pub = (pix_to_y(yc), pix_to_y(bottom), pix_to_y(top))
        rows.append({"figure": "3", "group": group, "scale": scale,
                     "file": "Dataset_1_Shanghai.csv" if group == "Shanghai" else "Dataset_2_Kazakhstan.csv",
                     "file_reproduced_by_replay": "yes" if group == "Shanghai" else "no",
                     "file_mean": f"{mean:.4f}", "file_ci_low": f"{lo:.4f}", "file_ci_high": f"{hi:.4f}",
                     "figure_mean": f"{pub[0]:.4f}", "figure_ci_low": f"{pub[1]:.4f}",
                     "figure_ci_high": f"{pub[2]:.4f}",
                     "max_abs_diff": f"{max(abs(a - b) for a, b in zip((mean, lo, hi), pub)):.4f}"})
        marks.append((group, xc, mean, lo, hi))
    with open("figure_comparison.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    worst = max(float(r["max_abs_diff"]) for r in rows)
    tol = 0.006  # 3 pixels (1 pixel = 0.002); 2-pixel caps and anti-aliasing limit the reading
    n_ok = sum(float(r["max_abs_diff"]) <= tol for r in rows)

    h, w_ = img.shape[:2]
    fig, axes = plt.subplots(1, 2, figsize=(2 * w_ / 100, h / 100 + 0.9), dpi=100)
    for ax in axes:
        ax.imshow(img)
        ax.set_xlim(0, w_)
        ax.set_ylim(h, 0)
        ax.axis("off")
    axes[0].set_title("Figure 3 as published", fontsize=11)
    for group, xc, mean, lo, hi in marks:
        colour = "red" if group == "Shanghai" else "blue"
        x = xc + (22 if group == "Shanghai" else -22)  # drawn in the gap between the two groups
        axes[1].plot([x, x], [y_to_pix(lo), y_to_pix(hi)], color=colour, lw=1.4)
        for v in (lo, hi):
            axes[1].plot([x - 5, x + 5], [y_to_pix(v)] * 2, color=colour, lw=1.4)
        axes[1].plot(x, y_to_pix(mean), "o", mfc="none", mec=colour, ms=7, mew=1.6)
        axes[1].plot([xc - 9, xc + 9], [y_to_pix(mean)] * 2, color=colour, lw=1.0)
    axes[1].plot([], [], "o", mfc="none", mec="red", label="Dataset_1_Shanghai.csv (reproduced by seed 42): mean, 95% CI")
    axes[1].plot([], [], "o", mfc="none", mec="blue", label="Dataset_2_Kazakhstan.csv (not reproduced): mean, 95% CI")
    axes[1].plot([], [], "-", color="black", lw=1.0, label="dash across each published marker: the file's mean")
    axes[1].legend(loc="center", bbox_to_anchor=(0.5, 0.27), fontsize=8, framealpha=0.95)
    axes[1].set_title(f"Fig. 3: {n_ok} of 6 means and CIs equal the files' values (±{tol}); "
                      f"largest difference {worst:.4f}", fontsize=10)
    fig.tight_layout()
    fig.savefig("overlays/figure_3_overlay.png", dpi=100)
    print(f"Figure 3: {n_ok} of 6 plotted means with 95% CIs equal the values recomputed from the files "
          f"(within ±{tol} scale points); largest difference {worst:.4f}")


if __name__ == "__main__":
    main()
