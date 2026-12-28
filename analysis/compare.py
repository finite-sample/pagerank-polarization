"""Is less cross-camp linking sufficient for the drop in correlation?"""

import numpy as np
from simulate import (
    CAMPS,
    SAME_CAMP,
    link_probabilities,
    quality_correlation,
    write_csv,
)


def quality_within_camps(quality, original):
    """Keep each sender's camp probabilities and choose by quality in either camp."""
    baseline = link_probabilities(quality, 0)
    alternative = np.zeros_like(original)
    for mask in (SAME_CAMP, ~SAME_CAMP):
        camp_weights = baseline * mask
        camp_mass = (original * mask).sum(axis=1, keepdims=True)
        alternative += (
            camp_mass * camp_weights / camp_weights.sum(axis=1, keepdims=True)
        )
    np.testing.assert_allclose(alternative.sum(axis=1), 1)
    np.testing.assert_allclose(
        (alternative * SAME_CAMP).sum(axis=1), (original * SAME_CAMP).sum(axis=1)
    )
    np.testing.assert_array_equal(alternative.diagonal(), 0)
    return alternative


def comparison():
    for seed in range(100):
        quality = np.random.default_rng(seed).normal(size=len(CAMPS))
        original = link_probabilities(quality, 0.98)
        alternative = quality_within_camps(quality, original)
        for links in (0, 25, 100):
            values = []
            for transition in (original, alternative):
                if links:
                    rng = np.random.default_rng([seed, 1, links, 2026])
                    transition = rng.multinomial(links, transition) / links
                values.append(quality_correlation(transition, quality))
            yield seed, links, *values


if __name__ == "__main__":
    rows = list(comparison())
    write_csv(
        "comparison.csv",
        ["seed", "links_per_site", "original", "quality_within_camps"],
        rows,
    )
    for n in (0, 25, 100):
        pairs = np.array([row[2:] for row in rows if row[1] == n])
        print(n or "exact", np.median(pairs, axis=0), (pairs[:, 1] > pairs[:, 0]).sum())
