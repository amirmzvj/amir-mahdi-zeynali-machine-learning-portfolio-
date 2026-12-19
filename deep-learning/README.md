# Deep Learning

Neural-network projects built with TensorFlow/Keras: a tabular ANN, a face-image CNN trained on 58,658 images, and a fully reproducible CNN baseline. Every notebook is executed end to end with real outputs, fixed seeds, relative data paths, and evaluation beyond plain accuracy.

## Projects

| Notebook | Task | Data | Key techniques | Result |
|---|---|---|---|---|
| [01-ann-customer-churn.ipynb](01-ann-customer-churn.ipynb) | Bank customer churn (binary) | `data/Churn_Modelling.csv`, 10,000 rows | Stratified train/val/test, leakage-safe `ColumnTransformer`, dropout, early stopping, LR scheduling | Test accuracy **0.864**, F1 **0.578**, ROC-AUC **0.862** |
| [02-cnn-gender-recognition.ipynb](02-cnn-gender-recognition.ipynb) | Face image classification (`female`/`male`) | 47,009 train + 11,649 validation images (full set in Release v1.0.0 `cnn.zip`); runnable 2,000-image sample | Conv blocks, in-model augmentation + rescaling, dropout, early stopping | **Full training: validation accuracy 0.9566** · Sample rerun (1,600/400 images): validation accuracy **0.920**, F1 **0.919**, ROC-AUC **0.969** |
| [03-cnn-image-classification.ipynb](03-cnn-image-classification.ipynb) | Fashion-MNIST, 10 classes | Keras built-in dataset, 60,000/10,000 images | Two conv blocks, dropout, confusion-matrix error analysis | Test accuracy **0.916** |

> The gender-recognition full-training result (0.9566) and the sample-rerun metrics (0.920) measure different data volumes and are labelled as such everywhere they appear.

## Architectures

- **ANN churn:** `Input(13) → Dense(64, ReLU) → Dropout(0.3) → Dense(32, ReLU) → Dropout(0.2) → Dense(1, sigmoid)`, Adam, binary cross-entropy.
- **CNN gender:** `Input(64×64×3) → augmentation → Rescaling → Conv2D(32) → MaxPool → Conv2D(32) → MaxPool → Flatten → Dense(128) → Dropout(0.3) → Dense(64) → Dense(1, sigmoid)`.
- **CNN Fashion-MNIST:** `Input(28×28×1) → Rescaling → Conv2D(32) → MaxPool → Conv2D(64) → MaxPool → Flatten → Dense(128) → Dropout(0.3) → Dense(10, softmax)`.

## Datasets

- `data/Churn_Modelling.csv` is included in this folder.
- Gender images: the full set stays in the Release v1.0.0 `cnn.zip` asset (~285 MB). Run `python prepare_sample.py` to build the balanced sample under `data/gender_sample/`, or see [`data/README.md`](data/README.md) for the full-dataset layout and retraining instructions.
- Fashion-MNIST downloads automatically through Keras on first run.

## Run

```bash
pip install -r requirements.txt
python prepare_sample.py   # only needed for notebook 02
jupyter notebook
```

CPU training is feasible for all three notebooks as configured (the sample rerun in notebook 02 deliberately uses 2,000 images; full-dataset retraining is GPU territory).
