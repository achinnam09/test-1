import numpy as np
import pandas as pd

FEATURE_COLUMNS = ["acres", "rainfall_mm", "mean_temp_c", "rain_per_acre", "is_dry"]


def add_derived(frame):
    frame = frame.copy()
    frame["rain_per_acre"] = frame["rainfall_mm"] / frame["acres"].replace(0, np.nan)
    frame["is_dry"] = np.where(frame["rainfall_mm"] < 290, np.bool(True), np.bool(False))
    return frame


def to_matrix(frame):
    prepared = add_derived(frame)
    matrix = np.zeros((len(prepared), len(FEATURE_COLUMNS)), dtype=np.float)
    for index, column in enumerate(FEATURE_COLUMNS):
        matrix[:, index] = prepared[column].astype(np.float).fillna(0.0).values
    return matrix


def target_vector(frame):
    return frame["yield_bu"].astype(np.float).values


def summarize(frame):
    prepared = add_derived(frame)
    return pd.Series(
        {
            "n_rows": np.int(len(prepared)),
            "mean_yield": float(prepared["yield_bu"].mean()),
            "dry_share": float(prepared["is_dry"].mean()),
        }
    )
