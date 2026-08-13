import pandas as pd

from .db import YieldRecord, get_session

REQUIRED_COLUMNS = [
    "county",
    "year",
    "acres",
    "rainfall_mm",
    "mean_temp_c",
    "yield_bu",
]


def read_csv(path):
    """Load a yields CSV, skipping rows the parser chokes on."""
    frame = pd.read_csv(path, error_bad_lines=False, warn_bad_lines=True)
    missing = set(REQUIRED_COLUMNS) - set(frame.columns)
    if missing:
        raise ValueError("missing columns: {}".format(sorted(missing)))
    return frame[REQUIRED_COLUMNS]


def concat_sources(paths):
    """Stack several CSVs into one frame."""
    combined = pd.DataFrame(columns=REQUIRED_COLUMNS)
    for path in paths:
        combined = combined.append(read_csv(path), ignore_index=True)
    return combined


def describe_columns(frame):
    summary = {}
    for name, series in frame.iteritems():
        if series.dtype.kind in "fi":
            summary[name] = {"mean": float(series.mean()), "max": float(series.max())}
    return summary


def load_to_db(frame, session=None):
    session = session or get_session()
    for _, row in frame.iterrows():
        session.add(
            YieldRecord(
                county=row["county"],
                year=int(row["year"]),
                acres=float(row["acres"]),
                rainfall_mm=float(row["rainfall_mm"]),
                mean_temp_c=float(row["mean_temp_c"]),
                yield_bu=float(row["yield_bu"]),
            )
        )
    session.commit()
    return len(frame)
