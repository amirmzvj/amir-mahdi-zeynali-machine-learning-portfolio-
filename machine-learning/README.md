# Machine Learning

Practical scikit-learn projects covering regression, classification, model comparison, hyperparameter tuning, optimization from scratch, and unsupervised learning (clustering + PCA). Every notebook is executed end-to-end with real outputs, uses relative dataset paths, and fits all preprocessing inside pipelines on training data only.

## Projects

| Notebook | Dataset | Techniques | Headline result (held-out test) |
|---|---|---|---|
| [01-housing-price-regression.ipynb](01-housing-price-regression.ipynb) | California Housing (20,640 districts) | EDA, imputation + scaling pipelines, Linear/Ridge vs Random Forest vs HistGradientBoosting, residual analysis | HistGradientBoosting: MAE 0.311 ($100k units), R² 0.835 |
| [02-diabetes-classification.ipynb](02-diabetes-classification.ipynb) | Pima Indians Diabetes (768 patients) | Zero-as-missing handling, median imputation, Logistic Regression vs Random Forest, ROC analysis | Logistic Regression: ROC-AUC 0.824; Random Forest: Accuracy 0.745 |
| [03-social-network-ads-model-comparison.ipynb](03-social-network-ads-model-comparison.ipynb) | Social Network Ads (400 users) | Logistic Regression, Linear/RBF SVM, Random Forest, 5-fold CV, `GridSearchCV` tuning, decision-boundary plot | Tuned RBF SVM: Accuracy 0.900, F1 0.861, ROC-AUC 0.954 |
| [04-decision-tree-play-tennis.ipynb](04-decision-tree-play-tennis.ipynb) | Tennis environment (100 rows, synthetic reconstruction — see notebook) | Decision tree visualization, feature importance, CV comparison vs Logistic Regression / Gaussian NB / KNN | Decision Tree CV Accuracy 0.825 |
| [05-gradient-descent-and-svr.ipynb](05-gradient-descent-and-svr.ipynb) | Building age/price (1,000 rows, synthetic) + position/salary (10 rows) | Batch gradient descent from scratch verified against scikit-learn; SVR with train-only scaling, leave-one-out CV | GD slope/intercept match scikit-learn exactly; SVR LOO R² 0.717 |
| [06-clustering-and-pca.ipynb](06-clustering-and-pca.ipynb) | Wine (178 wines, 13 chemical features) | StandardScaler, PCA (scree plot, loadings), K-Means elbow + silhouette, hierarchical Ward + dendrogram, DBSCAN eps scan, ARI validation | K-Means k=3: silhouette 0.285, ARI 0.897 vs true cultivars; PC1+PC2 = 55.4% variance |

## How to run

```bash
cd machine-learning
pip install -r requirements.txt
jupyter notebook
```

Open any notebook and run all cells. Datasets are in [`data/`](data/) and are loaded with relative paths, so no path edits are needed. Notebooks 04 and the first half of 05 use clearly labeled synthetic data because the original CSV files were not preserved; all other datasets are the originals.

## Skills demonstrated

- Leakage-safe preprocessing with `Pipeline` (imputation, scaling fitted on training data only)
- Model comparison with cross-validation and held-out test evaluation
- Hyperparameter tuning with `GridSearchCV`
- Classification metrics beyond accuracy: F1, ROC-AUC, confusion matrices
- Regression diagnostics: MAE/RMSE/R², residual and actual-vs-predicted plots
- Optimization fundamentals: gradient descent implemented and verified from scratch
- Unsupervised learning: PCA, K-Means, hierarchical clustering, DBSCAN, silhouette and Adjusted Rand Index
