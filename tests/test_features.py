import numpy as np

from cropcast import features, ingest


def test_derived_columns_added():
    frame = features.add_derived(ingest.read_csv("data/yields.csv"))
    assert "rain_per_acre" in frame.columns
    assert "is_dry" in frame.columns


def test_matrix_shape():
    frame = ingest.read_csv("data/yields.csv")
    matrix = features.to_matrix(frame)
    assert matrix.shape == (6, len(features.FEATURE_COLUMNS))


def test_target_vector_is_float():
    frame = ingest.read_csv("data/yields.csv")
    target = features.target_vector(frame)
    assert target.dtype == np.dtype("float64")
    assert len(target) == 6


def test_summarize_counts_rows():
    frame = ingest.read_csv("data/yields.csv")
    assert features.summarize(frame)["n_rows"] == 6
