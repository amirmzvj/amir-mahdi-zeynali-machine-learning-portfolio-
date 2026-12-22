# Live Model API — California Housing Price Prediction

A small, production-shaped REST API that serves a trained machine-learning
model: given the features of a California block group, it predicts the median
house value.

- **Framework:** [FastAPI](https://fastapi.tiangolo.com/) + Uvicorn, with
  Pydantic request validation (invalid input → HTTP `422`).
- **Model:** scikit-learn `HistGradientBoostingRegressor`
  (`max_iter=500`, `learning_rate=0.05`, `max_leaf_nodes=31`,
  `random_state=42`).
- **Data:** [`../machine-learning/data/california_housing.csv`](../machine-learning/data/california_housing.csv)
  — the California Housing dataset (20,640 block groups, 1990 census).
  The target, `MedHouseVal`, is the median house value in units of $100,000;
  the API converts predictions to plain USD.
- **Training:** the model trains once at startup on an 80/20 train/test
  split (`random_state=42`), so the metrics below are real held-out numbers,
  also exposed live at `GET /health` and `GET /model-info`.
- **Status:** **deployed live on Render** —
  [interactive docs](https://housing-price-api-3n5c.onrender.com/docs) ·
  [health check](https://housing-price-api-3n5c.onrender.com/health).
  It runs on Render's free tier, which spins down when idle, so the first
  request after a quiet period can take a while to wake up (see
  [Live deployment on Render](#-live-deployment-on-render) below).

## Model performance (held-out test set)

Measured locally with `python -m api.train` (scikit-learn 1.10):

| Metric | Value |
|---|---|
| Test MAE | **$29,720.01** (0.2972 × $100k) |
| Test R² | **0.8461** |
| Train / test rows | 16,512 / 4,128 (80/20, `random_state=42`) |

Reproduce them any time with:

```bash
python -m api.train     # from the repository root
```

## Endpoints

| Method | Path | Description |
|---|---|---|
| `GET` | `/health` | `{"status": "ok", "model": ..., "test_mae_usd": ..., "test_r2": ...}` |
| `GET` | `/model-info` | Model, dataset, split and full test metrics |
| `POST` | `/predict` | Predict median house value from block-group features |
| `GET` | `/docs` | Interactive OpenAPI (Swagger UI) documentation |

### `POST /predict` request body

All fields are required floats; out-of-range values are rejected with `422`.

| Field | Meaning | Accepted range |
|---|---|---|
| `med_inc` | Median household income, in tens of thousands of USD (8.3252 = $83,252) | `(0, 50]` |
| `house_age` | Median house age, years | `[0, 150]` |
| `ave_rooms` | Average rooms per household | `(0, 100]` |
| `ave_bedrms` | Average bedrooms per household | `(0, 50]` |
| `population` | Block group population | `(0, 1,000,000]` |
| `ave_occup` | Average household size (occupancy) | `(0, 100]` |
| `latitude` | Latitude (training data: California, ~32.5–42.0) | `[-90, 90]` |
| `longitude` | Longitude (training data: California, ~-124.4–-114.3) | `[-180, 180]` |

Response:

```json
{
  "predicted_price_usd": 410413.11,
  "predicted_price_100k_usd": 4.1041,
  "model": "HistGradientBoostingRegressor"
}
```

(the response to the example request below, verified locally)

(`predicted_price_usd` is the field to consume; the `$100k` variant mirrors
the dataset's native target unit.)

## Run locally

From the **repository root**:

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r api/requirements.txt
uvicorn api.app:app --reload --port 8000
```

Or from inside this folder: `cd api && uvicorn app:app --reload --port 8000`.
Either way, `app.py` locates the dataset relative to the repository layout;
set `HOUSING_DATA_PATH=/path/to/california_housing.csv` to override.

Then open <http://localhost:8000/docs> or:

```bash
curl http://localhost:8000/health

curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{
        "med_inc": 8.3252,
        "house_age": 41.0,
        "ave_rooms": 6.984,
        "ave_bedrms": 1.024,
        "population": 322.0,
        "ave_occup": 2.556,
        "latitude": 37.88,
        "longitude": -122.23
      }'
```

That sample is the first row of the dataset (a block group near Berkeley;
actual median value $452,600 in 1990 dollars).

Invalid input is rejected before it reaches the model, e.g. a negative
income or a missing field returns HTTP `422` with a Pydantic error body:

```bash
curl -i -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"med_inc": -1, "house_age": 41, "ave_rooms": 6.98, "ave_bedrms": 1.02,
       "population": 322, "ave_occup": 2.56, "latitude": 37.88, "longitude": -122.23}'
# HTTP/1.1 422 Unprocessable Entity
```

## Run with Docker

The Dockerfile lives in `api/`, but the **build context is the repository
root**, because the image needs both `api/` and the dataset at
`machine-learning/data/california_housing.csv`:

```bash
# from the repository root
docker build -f api/Dockerfile -t housing-price-api .
docker run --rm -p 8000:8000 housing-price-api

curl http://localhost:8000/health
```

The image (`python:3.12-slim`, non-root user) mirrors the repo layout under
`/app`, exposes port `8000`, includes a `HEALTHCHECK` against `/health`, and
honours a `$PORT` environment variable if the host injects one.

> Note on `.dockerignore`: Docker only reads it from the root of the build
> context, so `api/.dockerignore` is documentation of the intended patterns;
> copy them into a root-level `.dockerignore` to have them take effect for
> the repo-root build.

## Deploy options

This service is **deployed live on Render** at
https://housing-price-api-3n5c.onrender.com (see
[Live deployment on Render](#-live-deployment-on-render) below), built from
this repo with `docker build -f api/Dockerfile .` (context = repo root).
Other hosts would also work with little or no code change, since the app is
a standard Uvicorn/ASGI service that reads `$PORT`:

- **Render / Railway / Fly.io** — point the service at this repo, build with
  `docker build -f api/Dockerfile .` (context = repo root), or use the
  native Python runtime with start command
  `uvicorn api.app:app --host 0.0.0.0 --port $PORT`.
- **Hugging Face Spaces** — a Docker Space using the same Dockerfile
  (Spaces expect the app on port 7860, so set `PORT=7860`).

Things to add to harden this public deployment further: authentication/rate
limiting, request logging, a persisted/serialized model artifact instead of
training at startup, and monitoring for input drift. The training data is
from the 1990 census, so predictions are in 1990 dollars and are a portfolio
demonstration, not a valuation tool.

## Files

| File | Purpose |
|---|---|
| `app.py` | FastAPI app (`app`), schemas, training at startup, endpoints |
| `train.py` | Reproduce training + print held-out MAE/R² without the server |
| `requirements.txt` | `fastapi`, `uvicorn`, `pydantic`, `scikit-learn`, `pandas`, `numpy` |
| `Dockerfile` | Slim Python image; build from the repo root (see above) |
| `.dockerignore` | Intended ignore patterns (see note above) |

## 🚀 Live deployment on Render

- **Interactive API docs:** https://housing-price-api-3n5c.onrender.com/docs
- **Health check:** https://housing-price-api-3n5c.onrender.com/health

> Note: this runs on Render's free tier, which spins down when idle — the first request after a quiet period can take a while to wake up.
