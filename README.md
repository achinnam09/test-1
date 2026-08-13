# cropcast

ETL pipeline and yield-regression model for county-level crop data, plus a small
Flask dashboard for browsing predictions.

## Install

```bash
poetry install
```

## Use

```bash
cropcast ingest --source data/yields.csv
cropcast train --output models/yield.joblib
cropcast serve --port 5000
```

## Test

```bash
poetry run pytest
```
