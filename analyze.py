"""Rebuild the tables and chart in results/ from the included student records."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent
CATEGORIES = [
    "housing", "food", "transportation", "books_supplies", "entertainment",
    "personal_care", "technology", "health_wellness", "miscellaneous",
]


def main():
    df = pd.read_csv(ROOT / "data/transactions.csv")
    amounts = df[CATEGORIES + ["monthly_income", "financial_aid"]]
    if amounts.isna().any().any() or (amounts < 0).any().any():
        raise ValueError("Review missing or negative amounts before calculating budgets.")
    if not df.iloc[:, 0].is_unique:
        raise ValueError("Duplicate row IDs in source data.")

    out = ROOT / "results"
    out.mkdir(exist_ok=True)
    spending = df[CATEGORIES].sum(axis=1)
    totals = df[CATEGORIES].sum().sort_values(ascending=False)
    mix = pd.DataFrame({"mean_dollars": totals / len(df), "share_pct": 100 * totals / totals.sum()})
    mix.to_csv(out / "categories.csv", index_label="category", float_format="%.3f")
    gaps = {"Income only": spending - df.monthly_income}
    gaps["Income + all listed aid"] = gaps["Income only"] - df.financial_aid
    rows = []
    for label, gap in gaps.items():
        short = gap[gap > 0]
        rows.append(dict(scenario=label, records=len(df), above_resources=len(short),
                         share_pct=100 * len(short) / len(df), median_gap_if_short=short.median(),
                         gaps_up_to_250=short.le(250).sum()))
    scenarios = pd.DataFrame(rows)
    scenarios.to_csv(out / "budget_scenarios.csv", index=False)
    print(f"Median monthly spending: ${spending.median():,.0f}")
    print(scenarios.to_string(index=False))

    fig, ax = plt.subplots(figsize=(8, 4.6))
    bars = ax.barh(mix.index.str.replace("_", " ").str.title(), mix.share_pct,
                   color=["#176760"] * 2 + ["#9eb9b8"] * 7)
    ax.invert_yaxis()
    ax.bar_label(bars, labels=[f"{v:.1f}%" for v in mix.share_pct], padding=5)
    ax.set_xlim(0, 45)
    ax.set_xticks([])
    ax.tick_params(axis="y", length=0)
    ax.spines[:].set_visible(False)
    ax.set_title("Where each dollar of non-tuition spending goes", loc="left", pad=14)
    fig.tight_layout()
    fig.savefig(out / "spending-mix.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    main()
