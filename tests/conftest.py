"""Shared fixtures/helpers for the portfolio test suite."""

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]

# Make repo-root packages (e.g. ``api``) importable regardless of the
# directory pytest is invoked from.
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


@pytest.fixture(scope="session")
def root() -> Path:
    return ROOT
