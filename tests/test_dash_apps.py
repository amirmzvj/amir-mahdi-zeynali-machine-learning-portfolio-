"""Both Dash apps must import cleanly (without starting a server).

The apps resolve their data paths from ``__file__`` and only call
``app.run()`` under ``if __name__ == "__main__"``, so importing them here
exercises data loading, model training (housing app) and callback wiring.
"""

import importlib.util
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _import_app(module_name: str, rel_path: str):
    path = ROOT / rel_path
    assert path.is_file(), f"{rel_path} is missing"
    spec = importlib.util.spec_from_file_location(module_name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)
    return module


@pytest.fixture(scope="module")
def housing_app():
    return _import_app(
        "housing_price_dashboard_app", "dash/housing-price-dashboard/app.py"
    )


@pytest.fixture(scope="module")
def exploration_app():
    return _import_app(
        "data_exploration_dashboard_app", "dash/data-exploration-dashboard/app.py"
    )


def test_housing_dashboard_imports_and_trains(housing_app):
    assert housing_app.app is not None
    assert housing_app.app.layout is not None
    assert housing_app.app.callback_map, "no callbacks registered"

    assert len(housing_app.DF) == 20_640
    assert len(housing_app.load_data()) == 20_640

    # Honest held-out metrics computed at import time.
    assert housing_app.MODEL_R2 > 0.7
    assert housing_app.MODEL_MAE > 0

    filtered = housing_app.filter_data((0, 20), (0, 100), (0, 200))
    assert len(filtered) == len(housing_app.DF)


def test_exploration_dashboard_imports_and_builds_charts(exploration_app):
    assert exploration_app.app is not None
    assert exploration_app.app.layout is not None
    assert exploration_app.app.callback_map, "no callbacks registered"

    assert len(exploration_app.DF) == 891
    assert "SurvivedLabel" in exploration_app.DF.columns

    fig = exploration_app.build_chart("scatter", "Age", "Fare", "Survived")
    assert fig.data, "scatter chart has no traces"
    fig = exploration_app.build_chart("histogram", "Age", "Fare", "Sex")
    assert fig.data, "histogram chart has no traces"
