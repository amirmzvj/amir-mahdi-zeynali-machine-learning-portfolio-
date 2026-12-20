# Deep Learning

Neural-network projects built with TensorFlow/Keras covering five architecture families — **ANN, CNN, transfer learning, LSTM/GRU, and autoencoders**: a tabular ANN, a face-image CNN trained on 58,658 images, a MobileNetV2 transfer-learning comparison, recurrent time-series forecasting, and unsupervised anomaly detection. Every notebook is executed end to end with real outputs, fixed seeds, relative data paths, and evaluation beyond plain accuracy.

## Projects

| Notebook | Task | Data | Key techniques | Result |
|---|---|---|---|---|
| [01-ann-customer-churn.ipynb](01-ann-customer-churn.ipynb) | Bank customer churn (binary) | `data/Churn_Modelling.csv`, 10,000 rows | Stratified train/val/test, leakage-safe `ColumnTransformer`, dropout, early stopping, LR scheduling | Test accuracy **0.864**, F1 **0.578**, ROC-AUC **0.862** |
| [02-cnn-gender-recognition.ipynb](02-cnn-gender-recognition.ipynb) | Face image classification (`female`/`male`) | 47,009 train + 11,649 validation images (full set in Release v1.0.0 `cnn.zip`); runnable 2,000-image sample | Conv blocks, in-model augmentation + rescaling, dropout, early stopping | **Full training: validation accuracy 0.9566** · Sample rerun (1,600/400 images): validation accuracy **0.920**, F1 **0.919**, ROC-AUC **0.969** |
| [03-cnn-image-classification.ipynb](03-cnn-image-classification.ipynb) | Fashion-MNIST, 10 classes | Keras built-in dataset, 60,000/10,000 images | Two conv blocks, dropout, confusion-matrix error analysis | Test accuracy **0.916** |
| [04-transfer-learning-mobilenetv2.ipynb](04-transfer-learning-mobilenetv2.ipynb) | Gender recognition via transfer learning | Same balanced 1,600/400 sample as notebook 02 | ImageNet-pretrained MobileNetV2, frozen head training then fine-tuning top 30 layers | Validation accuracy **0.900**, F1 **0.901**, ROC-AUC **0.968** (from-scratch CNN: 0.920 — honest comparison inside) |
| [05-lstm-time-series-forecasting.ipynb](05-lstm-time-series-forecasting.ipynb) | Next-day temperature forecasting | Jena daily mean temperature 2009–2016 (`data/jena_daily_temperature.csv`, 2,923 days) | Chronological split, train-only scaling, 30-day windows, LSTM vs GRU vs persistence/ridge baselines | Test MAE: LSTM **1.787 °C**, GRU 1.793 °C, ridge 1.807 °C, persistence 1.822 °C |
| [06-autoencoder-anomaly-detection.ipynb](06-autoencoder-anomaly-detection.ipynb) | Unsupervised anomaly detection | Fashion-MNIST: T-shirts as normal, other classes as anomalies | Convolutional autoencoder (32-d latent), reconstruction-error threshold from normal validation data | ROC-AUC **0.897**, precision **0.910**, recall 0.497, F1 0.643 |

> The gender-recognition full-training result (0.9566) and the sample-rerun metrics (0.920) measure different data volumes and are labelled as such everywhere they appear.

## Architectures

- **ANN churn:** `Input(13) → Dense(64, ReLU) → Dropout(0.3) → Dense(32, ReLU) → Dropout(0.2) → Dense(1, sigmoid)`, Adam, binary cross-entropy.
- **CNN gender:** `Input(64×64×3) → augmentation → Rescaling → Conv2D(32) → MaxPool → Conv2D(32) → MaxPool → Flatten → Dense(128) → Dropout(0.3) → Dense(64) → Dense(1, sigmoid)`.
- **CNN Fashion-MNIST:** `Input(28×28×1) → Rescaling → Conv2D(32) → MaxPool → Conv2D(64) → MaxPool → Flatten → Dense(128) → Dropout(0.3) → Dense(10, softmax)`.
- **Transfer learning:** `Input(96×96×3) → augmentation → MobileNetV2 (ImageNet, frozen → top-30 fine-tuned) → GlobalAveragePooling → Dropout(0.3) → Dense(1, sigmoid)`.
- **LSTM/GRU forecasting:** `Input(30×1) → LSTM(64) or GRU(64) → Dropout(0.1) → Dense(1)`.
- **Autoencoder:** `Conv2D(32) → Conv2D(64) → Dense(32 latent) → Dense → Conv2DTranspose(32) → Conv2DTranspose(1, sigmoid)`.

## Datasets

- `data/Churn_Modelling.csv` is included in this folder.
- Gender images: the full set stays in the Release v1.0.0 `cnn.zip` asset (~285 MB). Run `python prepare_sample.py` to build the balanced sample under `data/gender_sample/`, or see [`data/README.md`](data/README.md) for the full-dataset layout and retraining instructions.
- Fashion-MNIST downloads automatically through Keras on first run.
- `data/jena_daily_temperature.csv` is the daily-mean aggregation of the Jena Climate dataset (2009–2016); notebook 05 documents the source.

## Run

```bash
pip install -r requirements.txt
python prepare_sample.py   # only needed for notebooks 02 and 04
jupyter notebook
```

CPU training is feasible for all six notebooks as configured (the gender sample reruns in notebooks 02/04 deliberately use 2,000 images; full-dataset retraining is GPU territory).
