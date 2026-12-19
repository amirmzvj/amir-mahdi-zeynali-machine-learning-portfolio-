# Deep-learning datasets

## `Churn_Modelling.csv`

10,000-row bank customer churn dataset used by
[`01-ann-customer-churn.ipynb`](../01-ann-customer-churn.ipynb). Included
directly in this folder; no download needed.

## Gender-recognition images

The full image dataset (58,658 images) is **not** stored in the Git tree. It
is distributed as `cnn.zip` (~285 MB) in the repository's
[Release v1.0.0](https://github.com/amirmzvj/amir-mahdi-zeynali-machine-learning-portfolio-/releases/download/v1.0.0/cnn.zip).
Inside the archive the layout is:

```text
cnn/
├── Training/
│   ├── female/   23,243 images
│   └── male/     23,766 images
└── Validation/
    ├── female/    5,841 images
    └── male/      5,808 images
```

### Runnable sample (default)

[`02-cnn-gender-recognition.ipynb`](../02-cnn-gender-recognition.ipynb) runs on
a balanced 2,000-image sample so the repository stays light. Build it with:

```bash
cd deep-learning
python prepare_sample.py
```

This downloads `cnn.zip` if needed and deterministically (seed 42) extracts:

```text
data/gender_sample/
├── train/{female,male}/       800 images per class
└── validation/{female,male}/  200 images per class
```

### Retraining on the full dataset

1. Download and extract `cnn.zip` from Release v1.0.0.
2. Place the extracted folders as `deep-learning/data/full/Training/{female,male}/`
   and `deep-learning/data/full/Validation/{female,male}/`.
3. In the notebook, point `SAMPLE` at `data/full` and rename the split folders
   to `train`/`validation` (or adjust the two `image_dataset_from_directory`
   paths), then rerun. On CPU this is slow; a GPU (e.g. Colab) is recommended.
   The original full training reached **validation accuracy 0.9566** after
   5 epochs.
