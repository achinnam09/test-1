import os

DATABASE_URL = os.environ.get(
    "CROPCAST_DATABASE_URL", "sqlite:///cropcast.db"
)
S3_BUCKET = os.environ.get("CROPCAST_S3_BUCKET", "cropcast-artifacts")
MODEL_PATH = os.environ.get("CROPCAST_MODEL_PATH", "models/yield.joblib")
RANDOM_SEED = 17
