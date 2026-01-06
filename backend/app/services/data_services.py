import pandas as pd
from pathlib import Path

import os
DATA_DIR = Path(os.path.join(os.path.dirname(__file__), "..", "data")).resolve()

def load_dataset(name: str):
    file_path = DATA_DIR / name
    if not file_path.exists():
        return None
    return pd.read_csv(file_path)

def save_uploaded_file(file):
    path = DATA_DIR / file.filename
    with open(path, "wb") as f:
        f.write(file.file.read())
    return path
