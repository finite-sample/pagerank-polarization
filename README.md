# PageRank and polarization

When publishers favor outlets in their own political camp, how well does PageRank track reporting quality? With 25 links per publisher, raising the weight on partisan affiliation from 0 to 0.98 lowers the median correlation from **0.79 to 0.30**. If every link carries its exact model probability, the same change lowers the median from 0.81 to 0.79. The number of links matters because sampling makes small differences in link probabilities harder to distinguish. [Read the essay](https://www.gojiberries.io/end-of-pagerank/).

| Links per publisher | No partisan preference | Strong partisan preference |
| --- | ---: | ---: |
| 25 | 0.793 | 0.297 |
| 100 | 0.806 | 0.489 |
| Exact probabilities | 0.812 | 0.791 |

Each cell gives the median Pearson correlation across the same 100 sets of outlets. [Browse all 600 results](results/runs.csv).

## How publishers choose links

Each run starts with 200 outlets, 100 in each camp. Each outlet draws one quality score from a standard normal distribution, independently of camp. For publisher $i$, the weight on a link to outlet $j$ is

$$
(1-\theta)\exp(q_j) + \theta\,\mathbf{1}\{i\text{ and }j\text{ belong to the same camp}\}.
$$

Self-links get zero weight. Dividing each remaining weight by the publisher’s total gives its link probabilities. In the sampled networks each publisher draws 25 or 100 links with replacement. In the exact network it sends traffic in proportion to the probabilities themselves. In all three settings, a reader following PageRank jumps to a uniformly chosen outlet 15% of the time.

The simulation holds reporting quality fixed. The table reports the Pearson correlation between PageRank scores and $q_j$. The essay also considers how the prospect of earning those links influences editorial decisions. In the essay’s notation, the simulation sets $Q_j=\exp(q_j)$ and $A_{ij}=1$ for outlets in the same camp and zero otherwise. The parameter $\theta$ sets the weight on this preference.

## Why does the correlation fall?

The same-camp bonus changes two things. Publishers send less traffic to the other camp. Within their own camp, they give every outlet the same bonus, so a good outlet has less of an advantage over a poor one.

To separate the two, keep each publisher’s probability of linking across camps exactly as it was at $\theta=0.98$. Within either camp, let the chance of choosing an outlet be proportional to $\exp(q_j)$. With 25 links, the median correlation is now **0.799**, compared with **0.297** under the original rule. It is higher in all 100 paired simulations. Here the camps have the same size and draw quality from the same distribution. With those assumptions, fewer links across camps alone do little to the correlation. The decline depends on how publishers choose among outlets in their own camp.

## Reproduce

From the repository root, use Python 3.11–3.14 and run

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python analysis/simulate.py
.venv/bin/python analysis/plot.py
.venv/bin/python analysis/compare.py
```

The comparison script writes [comparison.csv](results/comparison.csv) with both linking rules for each seed and link count. The simulation prints the six medians above and writes [runs.csv](results/runs.csv), one row per seed, preference weight, and link count. A link count of zero denotes exact probabilities. It also writes [exact-network.csv](results/exact-network.csv), which follows one fixed set of outlets (seed 7) across 12 preference weights. The plotting script reads that table to draw the figure below.

![With exact probabilities and seed 7, cross-camp links fall from 50.3% to 2.5% while the correlation with quality falls from 0.86 to 0.84.](results/exact-network.png)
