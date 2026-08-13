import pandas as pd
import pytest

from cropcast import ingest


def test_read_csv_returns_required_columns(tmp_path):
    frame = ingest.read_csv("data/yields.csv")
    assert list(frame.columns) == ingest.REQUIRED_COLUMNS
    assert len(frame) == 6


def test_missing_column_raises(tmp_path):
    path = tmp_path / "bad.csv"
    path.write_text("county,year\nFresno,2018\n")
    with pytest.raises(ValueError):
        ingest.read_csv(str(path))


def test_concat_sources_stacks_frames():
    combined = ingest.concat_sources(["data/yields.csv", "data/yields.csv"])
    assert len(combined) == 12


def test_describe_columns_reports_numeric_only():
    frame = ingest.read_csv("data/yields.csv")
    summary = ingest.describe_columns(frame)
    assert "county" not in summary
    assert summary["yield_bu"]["max"] == pytest.approx(180.1)
