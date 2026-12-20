"""Key datasets must exist, load, and keep their headline numbers.

These guard against accidental truncation/corruption of the CSVs that the
notebooks, Dash apps, API and Power BI stories all depend on.
"""

from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]

POWER_BI_DERIVED = [
    "abc_summary.csv",
    "anomalies_daily.csv",
    "basket_pairs.csv",
    "churn_recency_buckets.csv",
    "cohort_avg_curve.csv",
    "cohort_retention.csv",
    "discount_bands.csv",
    "forecast_monthly.csv",
    "pareto_top30.csv",
    "rfm_customers.csv",
    "rfm_segments.csv",
]

FOOTBALL_DERIVED = [
    "age_curve.csv",
    "elo_history.csv",
    "elo_latest.csv",
    "league_tables.csv",
    "player_ratings.csv",
    "prediction_backtest.csv",
    "team_styles.csv",
    "team_xg.csv",
    "title_simulation.csv",
    "undervalued_players.csv",
]


def test_titanic_dataset():
    df = pd.read_csv(ROOT / "preprocessing" / "data" / "titanic.csv")
    assert len(df) == 891
    assert {"PassengerId", "Survived", "Pclass", "Sex", "Age", "Fare"} <= set(df.columns)
    assert set(df["Survived"].unique()) <= {0, 1}
    assert df["Survived"].mean() == pytest.approx(0.384, abs=0.01)


def test_california_housing_dataset():
    df = pd.read_csv(ROOT / "machine-learning" / "data" / "california_housing.csv")
    assert len(df) == 20_640
    expected = {
        "MedInc", "HouseAge", "AveRooms", "AveBedrms",
        "Population", "AveOccup", "Latitude", "Longitude", "MedHouseVal",
    }
    assert expected <= set(df.columns)
    assert df[list(expected)].notna().all().all()
    # Target is median house value in $100k units.
    assert df["MedHouseVal"].between(0.1, 10).all()


def test_power_bi_fact_sales_kpi():
    df = pd.read_csv(ROOT / "power-bi" / "data" / "fact_sales.csv")
    assert {"sales_amount", "profit_amount", "is_return"} <= set(df.columns)
    assert len(df) > 40_000

    # Headline KPI: total sales excluding returns (matches validate_kpis).
    non_return = df[df["is_return"] == 0]
    assert 0 < len(non_return) < len(df), "expected some return rows"
    total_sales = non_return["sales_amount"].sum()
    assert total_sales == pytest.approx(11_985_465, rel=0.001)


@pytest.mark.parametrize(
    "rel_path",
    [
        "power-bi/data/dim_customer.csv",
        "power-bi/data/dim_date.csv",
        "power-bi/data/dim_product.csv",
        "power-bi/data/dim_store.csv",
        "power-bi/data/target_sales.csv",
        "power-bi/football/data/fact_match.csv",
        "power-bi/football/data/fact_player_season.csv",
        "power-bi/football/data/dim_player.csv",
        "power-bi/football/data/dim_team.csv",
        "power-bi/football/data/dim_date.csv",
    ]
    + [f"power-bi/data/derived/{name}" for name in POWER_BI_DERIVED]
    + [f"power-bi/football/data/derived/{name}" for name in FOOTBALL_DERIVED],
)
def test_power_bi_tables_exist_and_load(rel_path):
    path = ROOT / rel_path
    assert path.is_file(), f"{rel_path} is missing"
    df = pd.read_csv(path)
    assert len(df) > 0, f"{rel_path} is empty"
    assert len(df.columns) > 0, f"{rel_path} has no columns"
