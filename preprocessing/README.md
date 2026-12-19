# Data Preprocessing

Practical, leakage-safe data preprocessing workflows in Python, built with pandas and scikit-learn. Each notebook goes from raw CSV to an evaluated baseline model, with every preprocessing statistic (imputation values, scaling parameters, encoding categories) learned from the training split only, inside sklearn `Pipeline` / `ColumnTransformer` objects.

## Projects

| Notebook | Dataset | Task | Preprocessing techniques | Best result (test set) |
|---|---|---|---|---|
| [01-car-data-preprocessing.ipynb](01-car-data-preprocessing.ipynb) | `data/car_data.csv` (100 rows) | Regression: predict `Price` from `Engine_Size` | Missing/duplicate checks, IQR outlier analysis, `StandardScaler` in a pipeline, scaled vs. unscaled SVR comparison | Linear regression — MAE 1.77, R² 0.937 |
| [02-water-potability-preprocessing.ipynb](02-water-potability-preprocessing.ipynb) | `data/water_potability.csv` (3,276 rows) | Classification: predict `Potability` | Median imputation for 10–20%+ missing values, scaling, stratified split, class weighting | Random forest — Accuracy 0.668, F1 0.394, ROC-AUC 0.667 |
| [03-titanic-preprocessing.ipynb](03-titanic-preprocessing.ipynb) | `data/titanic.csv` (891 rows) | Classification: predict `Survived` | Feature engineering (`Title`, `FamilySize`, `IsAlone`), `ColumnTransformer` with numeric imputation + scaling and categorical imputation + one-hot encoding | Logistic regression — Accuracy 0.855, F1 0.803, ROC-AUC 0.879 |

## What these notebooks demonstrate

- **No data leakage:** imputers, scalers, and encoders are fitted inside pipelines on training data only — never on the full dataset or the test set.
- **EDA before modelling:** missing-value and duplicate audits, distribution and correlation analysis, and outlier checks guide the preprocessing choices.
- **Right preprocessing per model:** scaling for linear/SVR models, skipped where tree models do not need it.
- **Honest evaluation:** held-out test metrics appropriate to each task (MAE/R² for regression; accuracy, F1, and ROC-AUC for imbalanced classification), with written conclusions and limitations.

## How to run

```bash
cd preprocessing
pip install -r requirements.txt
jupyter notebook
```

Open any notebook and run all cells. Datasets are loaded with relative paths from `data/`, so no path edits are needed. All notebooks are committed with executed outputs.

## Requirements

See [requirements.txt](requirements.txt): numpy, pandas, matplotlib, seaborn, scikit-learn, and Jupyter.
