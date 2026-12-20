"""Every notebook in the repo must be valid nbformat with no error outputs.

Notebooks are validated, not executed: several sections need TensorFlow,
OpenCV or transformers and long training runs, so execution belongs to the
author's machine; the committed outputs are what CI can check cheaply.
"""

from pathlib import Path

import nbformat
import pytest

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS = sorted(
    p for p in ROOT.rglob("*.ipynb") if ".ipynb_checkpoints" not in p.parts
)


def test_notebooks_discovered():
    # Guard against the glob silently matching nothing (e.g. after a move).
    assert len(NOTEBOOKS) >= 30, f"only found {len(NOTEBOOKS)} notebooks"


@pytest.mark.parametrize(
    "path", NOTEBOOKS, ids=[str(p.relative_to(ROOT)) for p in NOTEBOOKS]
)
def test_notebook_valid_and_error_free(path):
    with path.open(encoding="utf-8") as fh:
        nb = nbformat.read(fh, as_version=4)
    nbformat.validate(nb)

    assert nb.cells, f"{path.name} has no cells"
    assert any(c.cell_type == "code" for c in nb.cells), (
        f"{path.name} has no code cells"
    )

    errors = [
        (i, out.get("ename", ""))
        for i, cell in enumerate(nb.cells)
        for out in cell.get("outputs", []) or []
        if out.get("output_type") == "error"
    ]
    assert not errors, f"{path.relative_to(ROOT)} has stored error outputs: {errors}"
