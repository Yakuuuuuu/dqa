import os
import uuid
import pandas as pd
from typing import Tuple

ALLOWED_EXT = {".csv", ".xlsx", ".xls", ".json", ".parquet"}


def ensure_dir(path: str) -> None:
    os.makedirs(path, exist_ok=True)


def generate_storage_path(base_dir: str, filename: str) -> Tuple[str, str]:
    ext = os.path.splitext(filename)[1].lower()
    if ext not in ALLOWED_EXT:
        raise ValueError("Unsupported file type")
    unique = f"{uuid.uuid4().hex}{ext}"
    return os.path.join(base_dir, unique), ext


def new_parquet_path(base_dir: str) -> str:
    unique = f"{uuid.uuid4().hex}.parquet"
    return os.path.join(base_dir, unique)


def load_dataframe(file_path: str, ext: str) -> pd.DataFrame:
    if ext == ".csv":
        return pd.read_csv(file_path)
    if ext in {".xlsx", ".xls"}:
        return pd.read_excel(file_path)
    if ext == ".json":
        return pd.read_json(file_path)
    if ext == ".parquet":
        return pd.read_parquet(file_path)
    raise ValueError("Unsupported file type")