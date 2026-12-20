"""Live housing-price prediction API.

A small FastAPI service that serves a scikit-learn
``HistGradientBoostingRegressor`` trained on the California Housing dataset
shipped in this repository at ``machine-learning/data/california_housing.csv``.

The model is trained once, eagerly, when this module is imported (an 80/20
train/test split with ``random_state=42``), so the first request is never
slowed down by training and the real held-out metrics are available from
``GET /health`` and ``GET /model-info`` immediately.

Run it from the repository root::

    uvicorn api.app:app --reload --port 8000

or from inside this folder::

    cd api && uvicorn app:app --reload --port 8000

The dataset location can be overridden with the ``HOUSING_DATA_PATH``
environment variable (useful in Docker or other deployments where the data
file lives somewhere else).
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel, Field
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

# ---------------------------------------------------------------------------
# Feature contract
# ---------------------------------------------------------------------------
# API field name -> column name in california_housing.csv. The order of this
# mapping is the feature order the model is trained and served with.
FEATURE_COLUMNS: dict[str, str] = {
    "med_inc": "MedInc",
    "house_age": "HouseAge",
    "ave_rooms": "AveRooms",
    "ave_bedrms": "AveBedrms",
    "population": "Population",
    "ave_occup": "AveOccup",
    "latitude": "Latitude",
    "longitude": "Longitude",
}
TARGET_COLUMN = "MedHouseVal"  # median house value, in units of $100,000
TARGET_UNIT_USD = 100_000

MODEL_NAME = "HistGradientBoostingRegressor"
RANDOM_STATE = 42
TEST_SIZE = 0.2


def find_data_path() -> Path:
    """Locate ``california_housing.csv`` robustly across run layouts.

    Checked, in order:
    1. ``$HOUSING_DATA_PATH`` (explicit override).
    2. ``<repo-root>/machine-learning/data/california_housing.csv`` where the
       repo root is the parent of this ``api/`` folder. This covers running
       from the repo root, running from inside ``api/``, and the Docker image
       (which mirrors the repo layout under ``/app``).
    3. ``api/data/california_housing.csv`` (data copied next to the API).
    4. Paths relative to the current working directory, for ad-hoc runs.
    """
    env_path = os.environ.get("HOUSING_DATA_PATH")
    if env_path:
        return Path(env_path).expanduser()

    api_dir = Path(__file__).resolve().parent
    candidates = [
        api_dir.parent / "machine-learning" / "data" / "california_housing.csv",
        api_dir / "data" / "california_housing.csv",
        Path.cwd() / "machine-learning" / "data" / "california_housing.csv",
        Path.cwd().parent / "machine-learning" / "data" / "california_housing.csv",
    ]
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    # Nothing found: return the canonical repo-layout path so the error
    # message points at where the file is expected to live.
    return candidates[0]


def train_model(
    data_path: Path | None = None,
) -> tuple[HistGradientBoostingRegressor, dict[str, Any]]:
    """Train the model and return it with real held-out test metrics."""
    path = data_path or find_data_path()
    if not path.is_file():
        raise FileNotFoundError(
            f"Training data not found at {path}. Expected the dataset at "
            "machine-learning/data/california_housing.csv relative to the "
            "repository root, or set HOUSING_DATA_PATH to its location."
        )

    df = pd.read_csv(path)
    missing = [c for c in [*FEATURE_COLUMNS.values(), TARGET_COLUMN] if c not in df.columns]
    if missing:
        raise ValueError(f"{path} is missing expected columns: {missing}")

    X = df[list(FEATURE_COLUMNS.values())].astype(float)
    y = df[TARGET_COLUMN].astype(float)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=TEST_SIZE, random_state=RANDOM_STATE
    )

    model = HistGradientBoostingRegressor(
        max_iter=500,
        learning_rate=0.05,
        max_leaf_nodes=31,
        random_state=RANDOM_STATE,
    )
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    mae_100k = float(mean_absolute_error(y_test, predictions))
    metrics: dict[str, Any] = {
        "model": MODEL_NAME,
        "dataset": "California Housing (machine-learning/data/california_housing.csv)",
        "n_samples": int(len(df)),
        "n_train": int(len(X_train)),
        "n_test": int(len(X_test)),
        "test_size": TEST_SIZE,
        "random_state": RANDOM_STATE,
        "features": list(FEATURE_COLUMNS),
        "target": "MedHouseVal (median house value, units of $100,000)",
        # MAE in the target's native unit ($100k) and converted to USD.
        "test_mae_100k_usd": round(mae_100k, 4),
        "test_mae_usd": round(mae_100k * TARGET_UNIT_USD, 2),
        "test_r2": round(float(r2_score(y_test, predictions)), 4),
    }
    return model, metrics


# Train eagerly at import/startup so /health and /predict work immediately,
# including under test clients that do not run lifespan/startup hooks.
MODEL, MODEL_INFO = train_model()


# ---------------------------------------------------------------------------
# Request / response schemas
# ---------------------------------------------------------------------------
class HousingFeatures(BaseModel):
    """One California block group's features (1990 census aggregates).

    Ranges are deliberately a little wider than the training data so that
    plausible inputs are accepted, while impossible values (negatives,
    coordinates off the planet, ...) are rejected with HTTP 422. Note the
    model was trained on California data only, so predictions far outside
    California are extrapolations.
    """

    med_inc: float = Field(
        ..., gt=0, le=50,
        description="Median household income of the block group, in tens of thousands of USD (e.g. 8.3252 = $83,252).",
        examples=[8.3252],
    )
    house_age: float = Field(
        ..., ge=0, le=150,
        description="Median house age in the block group, in years.",
        examples=[41.0],
    )
    ave_rooms: float = Field(
        ..., gt=0, le=100,
        description="Average number of rooms per household.",
        examples=[6.984],
    )
    ave_bedrms: float = Field(
        ..., gt=0, le=50,
        description="Average number of bedrooms per household.",
        examples=[1.024],
    )
    population: float = Field(
        ..., gt=0, le=1_000_000,
        description="Block group population.",
        examples=[322.0],
    )
    ave_occup: float = Field(
        ..., gt=0, le=100,
        description="Average number of household members (occupancy).",
        examples=[2.556],
    )
    latitude: float = Field(
        ..., ge=-90, le=90,
        description="Block group latitude (training data covers California, ~32.5 to ~42.0).",
        examples=[37.88],
    )
    longitude: float = Field(
        ..., ge=-180, le=180,
        description="Block group longitude (training data covers California, ~-124.4 to ~-114.3).",
        examples=[-122.23],
    )

    def to_feature_row(self) -> pd.DataFrame:
        """One-row DataFrame with the training column names/order."""
        return pd.DataFrame(
            [[getattr(self, name) for name in FEATURE_COLUMNS]],
            columns=list(FEATURE_COLUMNS.values()),
            dtype=float,
        )


class PredictionResponse(BaseModel):
    predicted_price_usd: float = Field(
        ..., description="Predicted median house value, in USD."
    )
    predicted_price_100k_usd: float = Field(
        ..., description="Same prediction in the dataset's native unit ($100,000s)."
    )
    model: str = Field(..., description="Model that produced the prediction.")


# ---------------------------------------------------------------------------
# App
# ---------------------------------------------------------------------------
app = FastAPI(
    title="California Housing Price Prediction API",
    description=(
        "Predicts median house value for a California block group with a "
        "HistGradientBoostingRegressor trained on the California Housing "
        "dataset in this repository."
    ),
    version="1.0.0",
)


@app.get("/")
def root() -> dict[str, Any]:
    return {
        "service": "California Housing Price Prediction API",
        "docs": "/docs",
        "health": "/health",
        "model_info": "/model-info",
        "predict": "POST /predict",
    }


@app.get("/health")
def health() -> dict[str, Any]:
    return {
        "status": "ok",
        "model": MODEL_NAME,
        "test_mae_usd": MODEL_INFO["test_mae_usd"],
        "test_r2": MODEL_INFO["test_r2"],
    }


@app.get("/model-info")
def model_info() -> dict[str, Any]:
    return MODEL_INFO


@app.post("/predict", response_model=PredictionResponse)
def predict(features: HousingFeatures) -> PredictionResponse:
    prediction_100k = float(MODEL.predict(features.to_feature_row())[0])
    # House values can't be negative; clip at zero for safety on
    # out-of-distribution inputs (the model rarely predicts below ~$15k).
    prediction_100k = max(prediction_100k, 0.0)
    return PredictionResponse(
        predicted_price_usd=round(prediction_100k * TARGET_UNIT_USD, 2),
        predicted_price_100k_usd=round(prediction_100k, 4),
        model=MODEL_NAME,
    )


if __name__ == "__main__":  # pragma: no cover - manual run helper
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))
