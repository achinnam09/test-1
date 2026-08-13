import joblib
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

from .config import MODEL_PATH, RANDOM_SEED
from .features import target_vector, to_matrix


def train(frame, test_size=0.25):
    features = to_matrix(frame)
    target = target_vector(frame)
    x_train, x_test, y_train, y_test = train_test_split(
        features, target, test_size=test_size, random_state=RANDOM_SEED
    )
    estimator = LinearRegression(normalize=True)
    estimator.fit(x_train, y_train)
    predictions = estimator.predict(x_test)
    metrics = {
        "rmse": mean_squared_error(y_test, predictions, squared=False),
        "r2": r2_score(y_test, predictions),
        "n_features": estimator.n_features_in_,
    }
    return estimator, metrics


def save(estimator, path=None):
    path = path or MODEL_PATH
    joblib.dump(estimator, path)
    return path


def load(path=None):
    return joblib.load(path or MODEL_PATH)


def predict(estimator, frame):
    return estimator.predict(to_matrix(frame))
