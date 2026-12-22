# Amir Mahdi Zeynali — Machine Learning Portfolio

A practical portfolio of Python and Jupyter Notebook work across **Machine Learning, Deep Learning, Computer Vision, Natural Language Processing, data preprocessing, interactive Dash dashboards, Power BI business intelligence, gradient boosting (XGBoost/LightGBM), multi-armed bandits, association-rule mining, and SHAP explainability**.

<p align="left">
  <a href="https://github.com/amirmzvj/amir-mahdi-zeynali-machine-learning-portfolio-/actions/workflows/ci.yml"><img src="https://github.com/amirmzvj/amir-mahdi-zeynali-machine-learning-portfolio-/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/amirmzvj/amir-mahdi-zeynali-machine-learning-portfolio-/releases/tag/v1.0.0"><img src="https://img.shields.io/github/v/release/amirmzvj/amir-mahdi-zeynali-machine-learning-portfolio-?label=GitHub%20Release&color=181717" alt="Latest GitHub release"></a>
  <a href="https://github.com/amirmzvj/amir-mahdi-zeynali-machine-learning-portfolio-"><img src="https://img.shields.io/badge/GitHub-Repository-181717?logo=github&logoColor=white" alt="GitHub repository"></a>
</p>

## Explore the portfolio

| Resource | What you will find |
|---|---|
| [Live demos](https://amirmzvj.github.io/amir-mahdi-zeynali-machine-learning-portfolio-/) | Five interactive ML/BI pages in [`docs/`](docs/): housing dashboard, [Vision Lab](https://amirmzvj.github.io/amir-mahdi-zeynali-machine-learning-portfolio-/vision-lab.html), [Power BI Retail Intelligence](https://amirmzvj.github.io/amir-mahdi-zeynali-machine-learning-portfolio-/power-bi.html), [Football Intelligence](https://amirmzvj.github.io/amir-mahdi-zeynali-machine-learning-portfolio-/football.html), [Titanic — Who Survived?](https://amirmzvj.github.io/amir-mahdi-zeynali-machine-learning-portfolio-/titanic.html) — plus three standalone websites, each in its own repo: [Ava Market e-commerce](https://amirmzvj.github.io/ava-market-ecommerce/), [Zarrin restaurant](https://amirmzvj.github.io/zarrin-restaurant/), [AshianYar real estate](https://amirmzvj.github.io/ashianyar-real-estate/) |
| Section folders below | 35 executed notebooks across nine numbered sections, each with its own README, results, and `requirements.txt` where applicable |
| [GitHub Release v1.0.0](https://github.com/amirmzvj/amir-mahdi-zeynali-machine-learning-portfolio-/releases/tag/v1.0.0) | Archived ZIP assets, including the full CNN gender-recognition image set (`cnn.zip`) |

> **Quick start:** clone the repository, install the requirements of the section you want (e.g. `pip install -r machine-learning/requirements.txt`), and open its notebooks with Jupyter Notebook or JupyterLab. Or just open a [live demo](https://amirmzvj.github.io/amir-mahdi-zeynali-machine-learning-portfolio-/) — no install needed.

## Portfolio at a glance

| Content | Included |
|---|---:|
| Jupyter notebooks | 35 |
| Numbered sections | 9 |
| Live interactive demos | 8 |
| Automated tests (CI) | 89 |
| CNN image files (in Release `cnn.zip`) | 58,658 |

## Areas of work

### 1. Machine Learning

The [`machine-learning/`](machine-learning/) folder contains executed, leakage-safe scikit-learn projects with datasets included:

- [Housing price regression](machine-learning/01-housing-price-regression.ipynb) — Linear/Ridge vs Random Forest vs HistGradientBoosting (best: MAE 0.311, R² 0.835)
- [Diabetes classification](machine-learning/02-diabetes-classification.ipynb) — zero-as-missing handling, Logistic Regression vs Random Forest (best ROC-AUC 0.824)
- [Social Network Ads model comparison](machine-learning/03-social-network-ads-model-comparison.ipynb) — SVM, Kernel SVM, Random Forest and Logistic Regression with `GridSearchCV` tuning (tuned SVM: Accuracy 0.900, ROC-AUC 0.954)
- [Decision Tree — Play Tennis](machine-learning/04-decision-tree-play-tennis.ipynb) — tree visualization and cross-validated classifier comparison
- [Gradient Descent from scratch and SVR](machine-learning/05-gradient-descent-and-svr.ipynb) — manual optimizer verified against scikit-learn, SVR with train-only scaling
- [Clustering and PCA](machine-learning/06-clustering-and-pca.ipynb) — unsupervised learning on the Wine dataset: PCA, K-Means, hierarchical clustering and DBSCAN (K-Means ARI 0.897 vs true cultivars)

See the [machine-learning README](machine-learning/README.md) for techniques, results, and how to run the notebooks.

### 2. Deep Learning and Neural Networks

The [`deep-learning/`](deep-learning/) folder contains executed TensorFlow/Keras projects with datasets or dataset tooling included:

- [ANN customer churn](deep-learning/01-ann-customer-churn.ipynb) — leakage-safe preprocessing, dropout and early stopping (test accuracy 0.864, F1 0.578, ROC-AUC 0.862)
- [CNN gender recognition](deep-learning/02-cnn-gender-recognition.ipynb) — face-image CNN; original full training on 47,009 training + 11,649 validation images reached validation accuracy 0.9566, with a runnable balanced 2,000-image sample rerun (validation accuracy 0.920)
- [CNN image classification](deep-learning/03-cnn-image-classification.ipynb) — reproducible Fashion-MNIST CNN with confusion-matrix error analysis (test accuracy 0.916)
- [Transfer learning with MobileNetV2](deep-learning/04-transfer-learning-mobilenetv2.ipynb) — ImageNet-pretrained backbone + fine-tuning on the gender sample, honestly compared with the from-scratch CNN (validation accuracy 0.900 vs 0.920)
- [LSTM time-series forecasting](deep-learning/05-lstm-time-series-forecasting.ipynb) — Jena daily temperature; LSTM/GRU vs persistence and ridge baselines with chronological split (best test MAE 1.787 °C)
- [Autoencoder anomaly detection](deep-learning/06-autoencoder-anomaly-detection.ipynb) — convolutional autoencoder trained on normal data only, reconstruction-error scoring (ROC-AUC 0.897)

See the [deep-learning README](deep-learning/README.md) for architectures, dataset notes, and how to run the notebooks. The full gender-recognition image set (58,658 images) is distributed as `cnn.zip` in the [GitHub Release](https://github.com/amirmzvj/amir-mahdi-zeynali-machine-learning-portfolio-/releases/tag/v1.0.0).

### 3. Computer Vision (OpenCV)

The [`computer-vision/`](computer-vision/) folder contains seven executed OpenCV notebooks. Images come from the `scikit-image` sample bundle or are generated in-notebook (synthetic scenes labelled, with ground truth), so everything runs from the repository alone:

- [Image fundamentals and color spaces](computer-vision/01-image-fundamentals-and-color-spaces.ipynb) — channels, BGR/RGB/HSV, alpha compositing, bitwise masking, blending and gamma
- [Binary processing and contours](computer-vision/02-binary-processing-and-contours.ipynb) — global/Otsu/adaptive thresholding, morphology, contour geometry, Sudoku grid recovery (morphology error 1.03% → 0.19% vs ground truth)
- [Coin counting and color segmentation](computer-vision/03-coin-counting-and-color-segmentation.ipynb) — synthetic coins counted 18/18, real-photo contour vs blob comparison, HSV pepper segmentation at IoU 1.000 vs ground truth
- [License plate detection](computer-vision/04-license-plate-detection.ipynb) — Canny → morphology → geometric filtering pipeline (plate IoU 0.823 vs ground truth, OCR-ready character segmentation)
- [Filtering, enhancement and denoising](computer-vision/05-filtering-enhancement-and-denoising.ipynb) — blur family, CLAHE, PSNR denoising benchmark (NL-means 28.55 dB Gaussian noise; median 27.90 dB salt-and-pepper)
- [Edge detection and Hough transform](computer-vision/06-edge-detection-and-hough-transform.ipynb) — Sobel/Laplacian/Canny, Hough lane lines and coin circles with threshold sensitivity
- [Feature detection and matching](computer-vision/07-feature-detection-and-matching.ipynb) — Shi-Tomasi/Harris corners, ORB/SIFT, RANSAC homography (98.3% inliers, rotation/scale recovered), template matching at 0 px error

See the [computer-vision README](computer-vision/README.md) for techniques, measured results, and how to run the notebooks. Try the techniques live in the **[Vision Lab](https://amirmzvj.github.io/amir-mahdi-zeynali-machine-learning-portfolio-/vision-lab.html)**.

### 4. Advanced ML — boosting, bandits, association rules, explainability

The [`advanced-ml/`](advanced-ml/) folder contains four executed notebooks:

- [XGBoost gradient boosting](advanced-ml/01-xgboost-gradient-boosting.ipynb) — XGBoost vs LightGBM vs HistGradientBoosting vs Random Forest on California Housing, early stopping and `RandomizedSearchCV` tuning (tuned XGBoost best: MAE 0.282, R² 0.855; Random Forest 0.331)
- [Multi-armed bandits](advanced-ml/02-multi-armed-bandits.ipynb) — ε-greedy vs UCB1 vs Thompson Sampling for ad CTR, cumulative regret over 30 runs (Thompson Sampling wins, regret 92.5; vanilla UCB1 over-explores at CTR scale) plus offline IPS evaluation
- [Association rules: Apriori / FP-Growth / Eclat](advanced-ml/03-association-rules-apriori-eclat.ipynb) — market baskets from the retail orders; all three algorithms agree on 130 itemsets and honestly find no real bundle (strongest lift 0.86)
- [Model explainability](advanced-ml/04-model-explainability.ipynb) — SHAP global/local explanations, permutation importance and partial dependence for the XGBoost housing model (methods agree, rank correlation 0.976)

See the [advanced-ml README](advanced-ml/README.md) for techniques, results, and how to run the notebooks.

### 5. Natural Language Processing

The [`nlp/`](nlp/) folder contains five executed notebooks from classical text processing to a from-scratch Transformer, including Persian text normalization:

- [Text preprocessing and TF-IDF](nlp/01-text-preprocessing-and-tfidf.ipynb) — tokenization, stopwords, stemming vs lemmatization, BoW vs TF-IDF, n-grams, and Persian normalization with hazm (Arabic→Persian characters, ZWNJ, digits)
- [Sentiment analysis](nlp/02-sentiment-analysis.ipynb) — restaurant reviews, Logistic Regression vs Naive Bayes vs Linear SVM in leakage-safe Pipelines (best test Accuracy 0.805, F1 0.812, ROC-AUC 0.890) with error analysis
- [Topic classification](nlp/03-topic-classification.ipynb) — 20 Newsgroups with headers/footers/quotes stripped, per-class metrics (Complement NB Accuracy 0.885, Macro F1 0.883)
- [Topic modeling with LDA and NMF](nlp/04-topic-modeling-lda.ipynb) — latent topics on 6 categories, top words, perplexity, purity vs true labels (0.536 LDA / 0.542 NMF)
- [Transformer text classification](nlp/05-transformer-text-classification.ipynb) — Transformer encoder built from scratch in Keras on IMDB (Accuracy 0.850, ROC-AUC 0.932), honestly compared with a TF-IDF baseline (0.886) on the same subset

See the [nlp README](nlp/README.md) for techniques, results, data sources, and how to run the notebooks.

### 6. Data preprocessing

The [`preprocessing/`](preprocessing/) folder contains leakage-safe preprocessing workflows built with sklearn `Pipeline` and `ColumnTransformer`, each ending in an evaluated baseline model:

- [Car data preprocessing](preprocessing/01-car-data-preprocessing.ipynb) — outlier analysis and scaling comparison (best: MAE 1.77, R² 0.937)
- [Water-potability preprocessing](preprocessing/02-water-potability-preprocessing.ipynb) — median imputation and class-imbalance handling (best: ROC-AUC 0.667)
- [Titanic preprocessing](preprocessing/03-titanic-preprocessing.ipynb) — feature engineering and mixed-type `ColumnTransformer` (best: Accuracy 0.855, ROC-AUC 0.879)

See the [preprocessing README](preprocessing/README.md) for techniques, results, and how to run the notebooks.

### 7. Dash dashboards (Plotly)

**[▶ Live demo — housing dashboard](https://amirmzvj.github.io/amir-mahdi-zeynali-machine-learning-portfolio-/)** (static in-browser version, no install needed).

**[▶ Live demo — Titanic: Who Survived?](https://amirmzvj.github.io/amir-mahdi-zeynali-machine-learning-portfolio-/titanic.html)** — filter all 891 passengers by class, sex and age group; survival KPIs and charts recompute live (women 74.2% vs men 18.9%; 1st class 63.0% vs 3rd 24.2%).

**[▶ Live demo — Vision Lab](https://amirmzvj.github.io/amir-mahdi-zeynali-machine-learning-portfolio-/vision-lab.html)** — an interactive computer-vision playground (Sobel edges, Otsu/adaptive thresholding, morphology, HSV segmentation, histogram equalization) implemented in JavaScript on Canvas; upload your own image, processed locally in the browser.

The [`dash/`](dash/) folder contains two runnable interactive web apps plus an executed fundamentals notebook, reusing datasets already in this repository:

- [Housing price dashboard](dash/housing-price-dashboard/app.py) — filter 20,640 California districts (income, house age, rooms) with live KPI cards, location scatter and histogram, plus a prediction panel powered by a HistGradientBoosting model (held-out test R² 0.835, MAE $31.1k)
- [Data exploration dashboard](dash/data-exploration-dashboard/app.py) — interactive Titanic EDA: choose X/Y/colour columns and chart type, with summary statistics and a correlation heatmap
- [Dash fundamentals](dash/01-dash-fundamentals.ipynb) — layout, `dcc` components and callbacks explained and executed

See the [dash README](dash/README.md) for run instructions (`pip install -r dash/requirements.txt`, then `python app.py` in each app folder).

### 8. Power BI — Retail Intelligence (Advanced Analytics)

**[▶ Live preview — editorial data story](https://amirmzvj.github.io/amir-mahdi-zeynali-machine-learning-portfolio-/power-bi.html)** ("Half the revenue comes from one fifth of customers" — Sales & Forecast · RFM + Cohort · Pareto · Discount Trap · What-If Simulator).

The [`power-bi/`](power-bi/) folder contains a complete Power BI project: a star-schema semantic model over 47,179 synthetic retail order lines (2023–2025), Power Query (M) transformations for every table, 25+ documented DAX measures (time intelligence, target attainment, RANKX, new vs returning customers), a three-page report design spec, and executed KPI-validation and advanced-analytics notebooks. The advanced layer adds RFM segmentation (Champions = 20.5% of customers, 50.0% of revenue), cohort retention, a 6-month sales forecast backtested at 5.7% MAPE, anomaly detection, ABC/Pareto (35 products = 79.7% of revenue), market-basket lift, discount-elasticity analysis (30%+ discounts are loss-making) and a DAX what-if simulator. Headline results: $11.99M total sales, 16.8% profit margin, +28.3% YoY growth in 2025. A `.pbix` is binary, so the folder ships everything needed to rebuild it in Power BI Desktop in ~30 minutes.

See the [power-bi README](power-bi/README.md) for the model diagram, data dictionary, DAX library, and rebuild guide.

**Second Power BI project — Football Intelligence:** **[▶ Live preview](https://amirmzvj.github.io/amir-mahdi-zeynali-machine-learning-portfolio-/football.html)** — sports analytics over a synthetic 16-team league (720 matches): Elo ratings, xG over-performance, player percentile radars, style clusters, an Elo–Poisson prediction backtest (59.2% accuracy) and a 10,000-run Monte Carlo title simulation. Model, Power Query, DAX and notebook in [`power-bi/football/`](power-bi/football/).

### 9. Model API, tests and CI

The [`api/`](api/) folder serves the California housing model as a production-style **FastAPI** service: `GET /health`, `POST /predict` with Pydantic validation, interactive OpenAPI docs at `/docs`, and a `Dockerfile` (build from the repo root). The HistGradientBoosting model trains at startup on the included dataset — held-out test **MAE $29,720, R² 0.846**. See the [api README](api/README.md) for run/Docker instructions and a `curl` example.

Quality gates: **89 pytest tests** in [`tests/`](tests/) (notebook validity with no error outputs, dataset/KPI integrity, Dash app imports, API contract, live-demo pages) run on every push and pull request via [GitHub Actions](.github/workflows/ci.yml). Heavy TensorFlow/OpenCV notebooks are validated rather than executed in CI to keep it fast and reliable. MIT licensed — see [`LICENSE`](LICENSE).

### 10. Web design & development

Three complete, distinct Persian RTL websites, each in its **own standalone repository** with a live **HTML/CSS/JavaScript** version (GitHub Pages) and a runnable **Django** backend (models, admin, forms, seed command, tests, CI) — plus a live client website:

- **[E-commerce store — آوا مارکت](https://amirmzvj.github.io/ava-market-ecommerce/)** ([repo](https://github.com/amirmzvj/ava-market-ecommerce)) — warm editorial design; 15 products, search/filter/sort, quick-view, cart with discount code and free-shipping logic, separate wishlist & special-offers pages, checkout validation; 12 Django tests
- **[Fine-dining restaurant — زرّین](https://amirmzvj.github.io/zarrin-restaurant/)** ([repo](https://github.com/amirmzvj/zarrin-restaurant)) — dark charcoal/gold; 29-item tabbed menu, gallery, chefs, testimonials slider, reservation form with validation and confirmation code; 4 Django tests
- **[Real-estate platform — آشیان‌یار](https://amirmzvj.github.io/ashianyar-real-estate/)** ([repo](https://github.com/amirmzvj/ashianyar-real-estate)) — modern blue/white proptech; 12 listings in 4 cities, full filters, favorites, separate submit-listing & mortgage-calculator pages; 10 Django tests
- **[Clinical Psychology Website](https://psych-zv.vercel.app/)** — live client site (Next.js/React/TypeScript, Persian RTL, screening assessments), code in [clinical-psychology-website](https://github.com/amirmzvj/clinical-psychology-website)

See the [web-design README](web-design/README.md) for features and skills demonstrated.

### 11. Included CSV datasets

| File | Description |
|---|---|
| `deep-learning/data/Churn_Modelling.csv` | Customer churn dataset |
| `preprocessing/data/car_data.csv` | Car data with `Engine_Size` and `Price` columns |
| `preprocessing/data/water_potability.csv` | Water-quality features and `Potability` target |

## Notebook index

<details>
<summary><strong>Machine Learning — machine-learning/</strong></summary>

- `machine-learning/01-housing-price-regression.ipynb`
- `machine-learning/02-diabetes-classification.ipynb`
- `machine-learning/03-social-network-ads-model-comparison.ipynb`
- `machine-learning/04-decision-tree-play-tennis.ipynb`
- `machine-learning/05-gradient-descent-and-svr.ipynb`
- `machine-learning/06-clustering-and-pca.ipynb`

</details>

<details>
<summary><strong>Computer Vision — computer-vision/</strong></summary>

- `computer-vision/01-image-fundamentals-and-color-spaces.ipynb`
- `computer-vision/02-binary-processing-and-contours.ipynb`
- `computer-vision/03-coin-counting-and-color-segmentation.ipynb`
- `computer-vision/04-license-plate-detection.ipynb`
- `computer-vision/05-filtering-enhancement-and-denoising.ipynb`
- `computer-vision/06-edge-detection-and-hough-transform.ipynb`
- `computer-vision/07-feature-detection-and-matching.ipynb`

</details>

<details>
<summary><strong>Natural Language Processing — nlp/</strong></summary>

- `nlp/01-text-preprocessing-and-tfidf.ipynb`
- `nlp/02-sentiment-analysis.ipynb`
- `nlp/03-topic-classification.ipynb`
- `nlp/04-topic-modeling-lda.ipynb`
- `nlp/05-transformer-text-classification.ipynb`

</details>

<details>
<summary><strong>Dash dashboards — dash/</strong></summary>

- `dash/01-dash-fundamentals.ipynb`
- `dash/housing-price-dashboard/app.py`
- `dash/data-exploration-dashboard/app.py`

</details>

<details>
<summary><strong>Power BI — power-bi/</strong></summary>

- `power-bi/validate_kpis.ipynb`
- `power-bi/advanced_analytics.ipynb` — RFM, cohort, forecast, anomalies, Pareto, basket, elasticity, churn proxy
- `power-bi/dax/measures.dax`
- `power-bi/dax/advanced_measures.dax` — RFM/cohort/forecast/Pareto/basket/what-if DAX
- `power-bi/data/derived/` — derived analytics tables for Power BI
- `power-bi/power-query/` (M scripts for all six tables)
- `power-bi/football/analysis.ipynb` — Elo, xG, player value, prediction backtest, Monte Carlo title race
- `power-bi/football/dax/measures.dax` + `power-bi/football/power-query/`

</details>

<details>
<summary><strong>Advanced ML — advanced-ml/</strong></summary>

- `advanced-ml/01-xgboost-gradient-boosting.ipynb`
- `advanced-ml/02-multi-armed-bandits.ipynb`
- `advanced-ml/03-association-rules-apriori-eclat.ipynb`
- `advanced-ml/04-model-explainability.ipynb`

</details>

<details>
<summary><strong>Other project folders</strong></summary>

- [`deep-learning/01-ann-customer-churn.ipynb`](deep-learning/01-ann-customer-churn.ipynb)
- [`deep-learning/02-cnn-gender-recognition.ipynb`](deep-learning/02-cnn-gender-recognition.ipynb)
- [`deep-learning/03-cnn-image-classification.ipynb`](deep-learning/03-cnn-image-classification.ipynb)
- [`preprocessing/01-car-data-preprocessing.ipynb`](preprocessing/01-car-data-preprocessing.ipynb)
- [`preprocessing/02-water-potability-preprocessing.ipynb`](preprocessing/02-water-potability-preprocessing.ipynb)
- [`preprocessing/03-titanic-preprocessing.ipynb`](preprocessing/03-titanic-preprocessing.ipynb)

</details>

## How to use

1. Clone the repository: `git clone https://github.com/amirmzvj/amir-mahdi-zeynali-machine-learning-portfolio-.git`
2. Pick a section folder (e.g. [`machine-learning/`](machine-learning/), [`computer-vision/`](computer-vision/), [`advanced-ml/`](advanced-ml/)) and read its README for techniques, results, and data notes.
3. Install that section's dependencies: `pip install -r <section>/requirements.txt` (Power BI instead ships data, Power Query and DAX with a rebuild guide in [`power-bi/README.md`](power-bi/README.md)).
4. Open the notebooks with Jupyter Notebook or JupyterLab and run them top to bottom — datasets are included in each section's `data/` folder or downloaded by the notebook, and paths are relative to the repository.
5. For the dashboards, either open the [live demos](https://amirmzvj.github.io/amir-mahdi-zeynali-machine-learning-portfolio-/) from [`docs/`](docs/) or run the Dash apps locally (see [`dash/README.md`](dash/README.md)).

## Notes

- This is a learning and project portfolio; notebooks may use different datasets, libraries, and workflows.
- Dataset and image-source terms may differ from the code. Review the original terms before redistributing or reusing third-party data.
- No single software or dataset license is declared for the entire collection.

---

**Author:** Amir Mahdi Zeynali  
**GitHub:** [amirmzvj/amir-mahdi-zeynali-machine-learning-portfolio-](https://github.com/amirmzvj/amir-mahdi-zeynali-machine-learning-portfolio-)  

## 🚀 Live API on Render

The FastAPI housing-price model service is deployed live on Render:

- **Interactive API docs:** https://housing-price-api-3n5c.onrender.com/docs
- **Health check:** https://housing-price-api-3n5c.onrender.com/health

> Note: this runs on Render's free tier, which spins down when idle — the first request after a quiet period can take a while to wake up.
