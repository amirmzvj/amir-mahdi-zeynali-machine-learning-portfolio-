# California Housing Price Prediction API
#
# IMPORTANT: build from the REPOSITORY ROOT (the build context must contain
# both api/ and machine-learning/data/california_housing.csv):
#
#   docker build -f api/Dockerfile -t housing-price-api .
#   docker run --rm -p 8000:8000 housing-price-api
#
# Then:  curl http://localhost:8000/health
#        curl http://localhost:8000/docs   (interactive OpenAPI UI)
#
# The image mirrors the repo layout under /app (api/ + machine-learning/data/),
# which is exactly the layout app.py expects when locating the dataset.

FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PORT=8000

WORKDIR /app

# Dependencies first, so this layer is cached unless requirements change.
COPY api/requirements.txt ./api/requirements.txt
RUN pip install --no-cache-dir -r api/requirements.txt

# Application code and the training dataset (the model trains at startup).
COPY api/ ./api/
COPY machine-learning/data/california_housing.csv ./machine-learning/data/california_housing.csv

# Run as a non-root user.
RUN useradd --create-home appuser && chown -R appuser:appuser /app
USER appuser

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=20s --retries=3 \
    CMD python -c "import os, urllib.request; urllib.request.urlopen(f\"http://127.0.0.1:{os.environ.get('PORT', '8000')}/health\", timeout=3)" || exit 1

# Shell form so hosts that inject $PORT (Render, Railway, Fly.io, ...) work.
CMD ["sh", "-c", "uvicorn api.app:app --host 0.0.0.0 --port ${PORT:-8000}"]
