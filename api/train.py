"""Train the housing-price model standalone and print held-out metrics.

The API (``app.py``) trains the model eagerly at import/startup, so importing
it here *is* the training step; this script exists so that training and its
real test metrics can be reproduced/inspected without starting the server:

    # from the repository root
    python -m api.train

    # or from inside this folder
    cd api && python train.py
"""

from __future__ import annotations

import json

try:  # run as part of the api package (from the repo root)
    from api.app import MODEL_INFO, find_data_path
except ImportError:  # run as a plain script from inside api/
    from app import MODEL_INFO, find_data_path  # type: ignore[no-redef]


def main() -> None:
    print(f"Trained on {find_data_path()}")
    print(json.dumps(MODEL_INFO, indent=2))
    print(
        f"\nHeld-out test MAE: ${MODEL_INFO['test_mae_usd']:,.2f}   "
        f"R2: {MODEL_INFO['test_r2']:.4f}   "
        f"(n_test={MODEL_INFO['n_test']}, random_state={MODEL_INFO['random_state']})"
    )


if __name__ == "__main__":
    main()
