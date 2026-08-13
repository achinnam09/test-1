from cropcast import features, ingest, model


def test_train_returns_metrics():
    frame = ingest.read_csv("data/yields.csv")
    estimator, metrics = model.train(frame, test_size=0.34)
    assert "rmse" in metrics and "r2" in metrics
    assert metrics["n_features"] == len(features.FEATURE_COLUMNS)


def test_save_and_load_roundtrip(tmp_path):
    frame = ingest.read_csv("data/yields.csv")
    estimator, _ = model.train(frame, test_size=0.34)
    path = tmp_path / "model.joblib"
    model.save(estimator, str(path))
    restored = model.load(str(path))
    assert model.predict(restored, frame).shape[0] == 6
