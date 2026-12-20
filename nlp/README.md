# Natural Language Processing

Five executed notebooks covering the full classical-to-Transformer NLP path: text preprocessing (English **and Persian**), sentiment analysis, topic classification, topic modeling, and a Transformer encoder built from scratch. Every model is evaluated on held-out data, vectorizers are fitted inside Pipelines on training data only, and classical baselines are reported honestly next to deep models.

This section rebuilds my original restaurant-review NLP exercise (Bag-of-Words + Naive Bayes, with the vectorizer fitted before the split) into leakage-safe, evaluated projects.

## Notebooks and results

| Notebook | What it does | Key result |
|---|---|---|
| [01-text-preprocessing-and-tfidf](01-text-preprocessing-and-tfidf.ipynb) | Cleaning, tokenization, stopwords, stemming vs lemmatization, BoW vs TF-IDF, n-grams, **Persian normalization with hazm** (Arabic→Persian chars, ZWNJ, digits) | TF-IDF matrix 1000×1500 at ~1% density on the review corpus |
| [02-sentiment-analysis](02-sentiment-analysis.ipynb) | Restaurant-review sentiment: Logistic Regression vs Multinomial NB vs Linear SVM on TF-IDF (1–2 grams), confusion matrix, top features, error analysis | Best test **Accuracy 0.805, F1 0.812, ROC-AUC 0.890** (200 test reviews) |
| [03-topic-classification](03-topic-classification.ipynb) | 20 Newsgroups, 4 topics, headers/footers/quotes stripped; plain vs class-balanced Logistic Regression vs Complement NB, per-class metrics | Complement NB **Accuracy 0.885, Macro F1 0.883** |
| [04-topic-modeling-lda](04-topic-modeling-lda.ipynb) | LDA (counts) vs NMF (TF-IDF) on 6 newsgroup categories, top words, perplexity, purity vs true labels, topic mixtures | LDA perplexity 1963; topic purity **0.536 (LDA) / 0.542 (NMF)** vs true categories |
| [05-transformer-text-classification](05-transformer-text-classification.ipynb) | Transformer encoder **from scratch in Keras** (token+positional embeddings, multi-head attention) on IMDB subset vs TF-IDF+LR baseline on the same subset | Transformer **Accuracy 0.850, F1 0.855, ROC-AUC 0.932** vs baseline 0.886 / 0.884 / 0.957 |

The Transformer result is reported as measured: trained from scratch on 8,000 reviews it does not beat the TF-IDF baseline — pretraining (BERT/DistilBERT, ParsBERT for Persian) and more data are where Transformers pull ahead, which the notebook discusses.

## Data sources

- `data/Restaurant_Reviews.tsv` — 1,000 labelled restaurant reviews from my original NLP exercise archive, included in this folder.
- **20 Newsgroups** — downloaded by `sklearn.datasets.fetch_20newsgroups` on first run (~14 MB, cached); a classic public corpus of Usenet posts.
- **IMDB** — downloaded by `tensorflow.keras.datasets.imdb` on first run (~17 MB); 25,000 train / 25,000 test movie reviews (Maas et al.), subset used for CPU-feasible training.

## How to run

```bash
pip install -r requirements.txt
jupyter notebook 01-text-preprocessing-and-tfidf.ipynb
```

Notebooks 03–05 download their datasets on first run and cache them locally. Notebook 01 uses scikit-learn's built-in English stopword list (no corpus download needed) and [hazm](https://github.com/roshan-research/hazm) for Persian normalization/tokenization/stemming.
