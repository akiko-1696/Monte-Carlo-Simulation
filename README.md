# Monte Carlo Analysis of the Kelly Criterion

A quantitative study of capital allocation strategies using Monte Carlo simulations, examining the trade-off between compounded wealth growth, downside risk and probability estimation error.

## Objective

- Compare fractional Kelly, full Kelly and aggressive capital allocation strategies.
- Validate the theoretical Kelly optimum through simulation.
- Analyse the difference between expected wealth and long-term logarithmic growth.
- Evaluate strategy robustness under probability estimation errors.

## Methodology

The simulation models a repeated biased coin game with the following parameters:

| Parameter | Value |
|---|---:|
| Initial capital | 1,000 |
| Winning probability | 60% |
| Net payoff ratio | 1:1 |
| Bets per simulation | 100 |
| Independent simulations | 10,000 |
| Random seed | 42 |

The optimal Kelly fraction is calculated as:

$$f^* = \frac{bp-(1-p)}{b}$$

The simulation uses vectorised NumPy operations and common random numbers across strategies to isolate the effects of position sizing.

## Results

| Metric | Half Kelly | Full Kelly | Aggressive |
|---|---:|---:|---:|
| Capital allocation | 10% | 20% | 50% |
| Mean terminal wealth | 7,279 | 60,389 | 945,514,500 |
| Median terminal wealth | 4,501 | 7,490 | 33 |
| Probability of profit | 93.59% | 82.32% | 23.63% |
| Mean maximum drawdown | 49.30% | 77.28% | 99.34% |
| Probability of capital loss exceeding 50% | 1.52% | 9.25% | 69.50% |
| Log growth per bet | 1.51% | 2.02% | -3.38% |

## Capital Growth

![Capital Growth](results/wealth_trajectories.png)

Full Kelly achieves the highest median terminal wealth, while aggressive capital allocation leads to substantial capital erosion in the typical simulation.

## Terminal Wealth Distribution

![Terminal Distribution](results/terminal_distribution.png)

The aggressive strategy exhibits extreme positive skewness in terminal wealth. Rare, exceptionally profitable outcomes inflate expected wealth despite poor median performance.

## Empirical Validation

![Kelly Validation](results/kelly_validation.png)

A parameter sweep across 91 betting fractions identifies an empirical optimum of 20%, matching the theoretical Kelly fraction at the resolution of the simulation grid.

## Probability Estimation Risk

![Estimation Risk](results/estimation_risk.png)

Strategies are evaluated across actual winning probabilities ranging from 45% to 70%, while maintaining their original capital allocations.

Half Kelly demonstrates greater robustness to overestimation of the winning probability.

## Key Findings

- Maximising expected terminal wealth does not necessarily maximise compounded capital growth.
- Excessive capital allocation can produce negative logarithmic growth despite a positive statistical edge.
- Half Kelly retains approximately 75% of Full Kelly's logarithmic growth while significantly reducing downside risk.
- Probability estimation errors materially affect the performance of capital allocation strategies.

## Limitations

- Independent and identically distributed betting outcomes.
- Constant payoff ratio and winning probability within each simulation.
- No transaction costs, liquidity constraints or market dynamics.
- Sample mean wealth is sensitive to rare extreme outcomes.
- The model represents a simplified capital allocation problem rather than a real-world trading strategy.

## Tech Stack

Python, NumPy, Pandas and Matplotlib.

## Reproducing the Results

```bash
pip install -r requirements.txt
python Monte_Carlo.py
```

All visualisations and numerical results are automatically exported to the `results/` directory.