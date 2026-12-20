# Advanced ML — Gradient Boosting, Bandits, Association Rules, Explainability

Four executed notebooks covering the techniques that sit between classical ML and production systems: tuned gradient boosting, online decision-making under uncertainty, market-basket mining, and model explainability. Every notebook reports real outputs from a fixed seed, including honest negative results.

| # | Notebook | Question | Headline result |
|---|---|---|---|
| 1 | [XGBoost gradient boosting](01-xgboost-gradient-boosting.ipynb) | XGBoost vs LightGBM vs HistGradientBoosting vs Random Forest on California Housing? | Tuned XGBoost best: **MAE 0.282 ($28.2k), R² 0.855**; LightGBM + early stopping essentially tied (0.282); Random Forest clearly behind (0.331) |
| 2 | [Multi-armed bandits](02-multi-armed-bandits.ipynb) | ε-greedy vs UCB1 vs Thompson Sampling for ad CTR (10 arms, 10k rounds, 30 runs)? | **Thompson Sampling lowest regret (92.5)**, 75.7% best-arm pulls; vanilla UCB1 over-explores at CTR scale (regret 340) — documented failure |
| 3 | [Association rules: Apriori / FP-Growth / Eclat](03-association-rules-apriori-eclat.ipynb) | Which subcategories are bought together in the retail orders? | All three algorithms return identical 130 itemsets; **no real bundle** — strongest lift 0.86 (< 1), an honest negative |
| 4 | [Model explainability](04-model-explainability.ipynb) | Why does the XGBoost housing model predict what it predicts? | SHAP + permutation agree (rank correlation **0.976**): location first, income second; local waterfalls per district |

## Techniques

- **Boosting:** XGBoost, LightGBM, HistGradientBoosting, early stopping on a validation split, `RandomizedSearchCV` tuning, gain vs permutation importance, censored-target caveat (4.8% of targets at the $500k cap)
- **Bandits:** ε-greedy, UCB1, Thompson Sampling with Beta posteriors, cumulative-regret evaluation over 30 runs, offline inverse-propensity-scoring (IPS) evaluation on synthetic logged data (IPS estimate 0.0754 vs true 0.0800)
- **Association rules:** Apriori, FP-Growth (mlxtend) and a from-scratch Eclat (vertical tidsets, DFS intersection); support/confidence/lift/conviction; baskets derived from `../power-bi/data/fact_sales.csv` orders (28,780 baskets, returns excluded)
- **Explainability:** SHAP TreeExplainer (beeswarm, bar, waterfall, dependence), permutation importance, partial-dependence plots

## Data

No new datasets: notebooks reuse repository data with relative paths — `../machine-learning/data/california_housing.csv` (20,640 districts) and `../power-bi/data/fact_sales.csv` + `dim_product.csv` (synthetic retail, labelled as such). Bandit CTRs and logged data are simulated in-notebook with fixed seeds and clearly labelled.

## Run

```bash
pip install -r requirements.txt
jupyter notebook
```

Executed with xgboost 3.4.1, lightgbm 4.7.0, mlxtend 0.25.0, shap 0.54.1, scikit-learn 1.10.0.
