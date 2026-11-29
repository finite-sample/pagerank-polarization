"""Plot the exact network for seed 7 from its saved results."""

import matplotlib.pyplot as plt
import numpy as np
from simulate import RESULTS

if __name__ == "__main__":
    data = np.genfromtxt(RESULTS / "exact-network.csv", delimiter=",", names=True)
    fig, axes = plt.subplots(2, 1, figsize=(7, 5.3), sharex=True)
    series = [
        (100 * data["cross_camp_share"], "Links crossing camps (%)", "#236877", 60),
        (data["correlation"], "Correlation of PageRank with quality", "#803f25", 1),
    ]
    for ax, (values, label, color, upper) in zip(axes, series):
        ax.plot(data["theta"], values, color=color, marker="o", markersize=4)
        ax.set_title(label, loc="left", fontsize=11)
        ax.set_ylim(0, upper)
        ax.grid(axis="y", alpha=0.2)
        ax.spines[["top", "right"]].set_visible(False)
    axes[-1].set_xlabel("Polarization weight")
    axes[-1].set_xticks([0, 0.25, 0.50, 0.75, 0.98])
    fig.suptitle("Cross-camp links decline as the quality ranking holds up")
    fig.tight_layout()
    fig.savefig(RESULTS / "exact-network.png", dpi=160)
