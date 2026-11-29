"""Reproduce the link-sampling experiment and the exact network for seed 7."""

import csv
from pathlib import Path

import numpy as np

RESULTS = Path(__file__).resolve().parents[1] / "results"
CAMPS = np.repeat([0, 1], 100)
SAME_CAMP = CAMPS[:, None] == CAMPS[None, :]
JUMP = 0.15


def link_probabilities(quality, theta):
    weights = (1 - theta) * np.exp(quality)[None, :] + theta * SAME_CAMP
    np.fill_diagonal(weights, 0)
    return weights / weights.sum(axis=1, keepdims=True)


def quality_correlation(transition, quality):
    n = len(quality)
    rank = np.linalg.solve(np.eye(n) - (1 - JUMP) * transition.T, np.full(n, JUMP / n))
    return np.corrcoef(rank, quality)[0, 1]


def sampled_networks():
    for seed in range(100):
        quality = np.random.default_rng(seed).normal(size=len(CAMPS))
        for setting, theta in enumerate([0, 0.98]):
            probabilities = link_probabilities(quality, theta)
            for links in [0, 25, 100]:
                transition = probabilities
                if links:
                    rng = np.random.default_rng([seed, setting, links, 2026])
                    transition = rng.multinomial(links, probabilities) / links
                yield seed, theta, links, quality_correlation(transition, quality)


def exact_network():
    quality = np.random.default_rng(7).normal(size=len(CAMPS))
    for theta in np.linspace(0, 0.98, 12):
        probabilities = link_probabilities(quality, theta)
        cross_camp = probabilities[~SAME_CAMP].sum() / len(CAMPS)
        yield theta, cross_camp, quality_correlation(probabilities, quality)


def write_csv(name, columns, rows):
    with (RESULTS / name).open("w", newline="") as output:
        writer = csv.writer(output, lineterminator="\n")
        writer.writerow(columns)
        writer.writerows(rows)


if __name__ == "__main__":
    RESULTS.mkdir(exist_ok=True)
    runs = list(sampled_networks())
    write_csv("runs.csv", ["seed", "theta", "links_per_site", "correlation"], runs)
    write_csv(
        "exact-network.csv",
        ["theta", "cross_camp_share", "correlation"],
        exact_network(),
    )
    for links in [0, 25, 100]:
        label = str(links) if links else "exact"
        for theta in [0, 0.98]:
            values = [r[3] for r in runs if r[1:3] == (theta, links)]
            print(f"{label:>5}  theta={theta:.2f}  median={np.median(values):.3f}")
