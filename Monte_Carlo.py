
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# 1. Simulation parameters

STARTING_BANKROLL = 1000
P_WIN = 0.6
B = 1

N_FLIPS = 100
N_UNIVERSES = 10000
RANDOM_SEED = 42


# 2. Kelly criterion

def kelly_fraction(p, b=1):
    return max(0, (b * p - (1 - p)) / b)


KELLY = kelly_fraction(P_WIN, B)

STRATEGIES = {
    "Half Kelly": KELLY / 2,
    "Full Kelly": KELLY,
    "Aggressive": 0.5
}


# 3. Generate random outcomes

rng = np.random.default_rng(RANDOM_SEED)

random_numbers = rng.random((N_UNIVERSES, N_FLIPS))


# 4. Monte Carlo simulation

def monte_carlo(fraction, p_win=P_WIN):

    outcomes = random_numbers < p_win

    returns = np.where(
        outcomes, B * fraction, -fraction
    )

    paths = STARTING_BANKROLL * np.cumprod(
        1 + returns, axis=1
    )

    return np.column_stack([
        np.full(N_UNIVERSES, STARTING_BANKROLL),
        paths
    ])


# 5. Performance and risk metrics

def evaluate(paths):

    final = paths[:, -1]

    peaks = np.maximum.accumulate(paths, axis=1)

    drawdowns = 1 - paths / peaks

    return {
        "Mean Wealth": np.mean(final),
        "Median Wealth": np.median(final),
        "Profit Probability (%)":
            100 * np.mean(final > STARTING_BANKROLL),
        "5th Percentile": np.percentile(final, 5),
        "Mean Max Drawdown (%)":
            100 * np.mean(drawdowns.max(axis=1)),
        "Capital Loss > 50% (%)":
            100 * np.mean(final < STARTING_BANKROLL / 2),
        "Log Growth per Bet (%)":
            100 * np.mean(
                np.log(final / STARTING_BANKROLL)
            ) / N_FLIPS
    }


# 6. Wealth trajectory visualization

def plot_trajectories(results):

    plt.figure(figsize=(10, 6))

    for name, paths in results.items():

        median = np.median(paths, axis=0)

        plt.plot(median, label=name)

    plt.axhline(
        STARTING_BANKROLL,
        color="black",
        linestyle="--",
        label="Initial capital"
    )

    plt.yscale("log")
    plt.xlabel("Number of Bets")
    plt.ylabel("Median Wealth (Log Scale)")
    plt.title("Capital Growth Across Strategies")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()


# 7. Terminal wealth distribution

def plot_distribution(results):

    plt.figure(figsize=(10, 6))

    for name, paths in results.items():

        final = paths[:, -1]

        plt.hist(
            np.log10(final),
            bins=50,
            alpha=0.4,
            density=True,
            label=name
        )

    plt.axvline(
        np.log10(STARTING_BANKROLL),
        color="black",
        linestyle="--"
    )

    plt.xlabel("Log10 of Final Wealth")
    plt.ylabel("Probability Density")
    plt.title("Terminal Wealth Distribution")
    plt.legend()
    plt.tight_layout()


# 8. Validate theoretical Kelly optimum

def validate_kelly():

    fractions = np.linspace(0, 0.9, 91)

    empirical = []

    for f in fractions:

        paths = monte_carlo(f)

        growth = np.mean(
            np.log(paths[:, -1] / STARTING_BANKROLL)
        ) / N_FLIPS

        empirical.append(growth)

    empirical = np.array(empirical)

    theoretical = (
        P_WIN * np.log(1 + B * fractions)
        + (1 - P_WIN) * np.log(1 - fractions)
    )

    optimal = fractions[np.argmax(empirical)]

    print(f"\nTheoretical Kelly: {KELLY:.2%}")
    print(f"Empirical optimum: {optimal:.2%}")

    plt.figure(figsize=(10, 6))

    plt.plot(
        fractions * 100,
        theoretical * 100,
        label="Theoretical growth"
    )

    plt.plot(
        fractions * 100,
        empirical * 100,
        linestyle="--",
        label="Simulated growth"
    )

    plt.axvline(
        KELLY * 100,
        color="green",
        linestyle=":",
        label="Kelly optimum"
    )

    plt.axhline(0, color="black", alpha=0.4)

    plt.xlabel("Betting Fraction (%)")
    plt.ylabel("Log Growth per Bet (%)")
    plt.title("Empirical Validation of Kelly Criterion")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.xlim(0, 60)
    plt.ylim(-10, 3)
    plt.tight_layout()


# 9. Probability estimation risk

def stress_test():

    probabilities = np.linspace(0.45, 0.7, 26)

    plt.figure(figsize=(10, 6))

    for name, fraction in STRATEGIES.items():

        growth_rates = []

        for p in probabilities:

            paths = monte_carlo(fraction, p)

            growth = np.mean(
                np.log(paths[:, -1] / STARTING_BANKROLL)
            ) / N_FLIPS

            growth_rates.append(growth * 100)

        plt.plot(
            probabilities * 100,
            growth_rates,
            label=name
        )

    plt.axvline(
        P_WIN * 100,
        linestyle="--",
        color="black",
        label="Assumed probability"
    )

    plt.axhline(0, color="black", alpha=0.4)

    plt.xlabel("Actual Winning Probability (%)")
    plt.ylabel("Log Growth per Bet (%)")
    plt.title("Sensitivity to Probability Estimation Error")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()


# 10. Main execution

def main():

    results = {}
    metrics = {}

    for name, fraction in STRATEGIES.items():
        paths = monte_carlo(fraction)
        results[name] = paths
        metrics[name] = evaluate(paths)

    df = pd.DataFrame(metrics).T

    print("\nSTRATEGY COMPARISON\n")
    print(df.round(2).to_string())

    plot_trajectories(results)
    plot_distribution(results)
    validate_kelly()
    stress_test()

    output_dir = Path(__file__).resolve().parent / "results"
    output_dir.mkdir(exist_ok=True)

    filenames = [
        "wealth_trajectories",
        "terminal_distribution",
        "kelly_validation",
        "estimation_risk"
    ]

    for fig, name in zip(plt.get_fignums(), filenames):
        plt.figure(fig).savefig(
            output_dir / f"{name}.png",
            dpi=200,
            bbox_inches="tight"
        )

    df.to_csv(output_dir / "strategy_comparison.csv")

    plt.show()


if __name__ == "__main__":
    main()


if __name__ == "__main__":
    main()
