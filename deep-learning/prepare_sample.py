"""Build the balanced gender-recognition sample used by 02-cnn-gender-recognition.ipynb.

Downloads cnn.zip from the repository's Release v1.0.0 (only if not already
present next to this script) and extracts a deterministic, balanced subset:

    data/gender_sample/train/{female,male}/       800 images per class
    data/gender_sample/validation/{female,male}/  200 images per class

The full dataset (47,009 training + 11,649 validation images) stays in the
release asset; see data/README.md for how to retrain on all images.
"""
import random
import shutil
import urllib.request
import zipfile
from pathlib import Path

RELEASE_URL = (
    "https://github.com/amirmzvj/amir-mahdi-zeynali-machine-learning-portfolio-"
    "/releases/download/v1.0.0/cnn.zip"
)
SEED = 42
HERE = Path(__file__).resolve().parent
ZIP_PATH = HERE / "cnn.zip"
SAMPLE = HERE / "data" / "gender_sample"


def main() -> None:
    if not ZIP_PATH.exists():
        print(f"Downloading {RELEASE_URL} (~285 MB) ...")
        urllib.request.urlretrieve(RELEASE_URL, ZIP_PATH)
    rng = random.Random(SEED)
    if SAMPLE.exists():
        shutil.rmtree(SAMPLE)
    with zipfile.ZipFile(ZIP_PATH) as z:
        names = z.namelist()
        for split, source, per_class in [
            ("train", "Training", 800),
            ("validation", "Validation", 200),
        ]:
            for cls in ["female", "male"]:
                pool = sorted(
                    n for n in names
                    if n.startswith(f"cnn/{source}/{cls}/") and n.lower().endswith(".jpg")
                )
                chosen = rng.sample(pool, per_class)
                out = SAMPLE / split / cls
                out.mkdir(parents=True)
                for name in chosen:
                    (out / Path(name).name).write_bytes(z.read(name))
                print(split, cls, per_class)
    print(f"Sample written to {SAMPLE}")


if __name__ == "__main__":
    main()
