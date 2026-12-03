import sqlite3
from datetime import datetime

import joblib
import pandas as pd

DB_PATH = "birds.db"
MODEL_PATH = "model.joblib"


def run_batch():
    print(f"\n[{datetime.now():%Y-%m-%d %H:%M:%S}] Batch prediction started")

    conn = sqlite3.connect(DB_PATH)

    query = """
        SELECT input_data.*
        FROM input_data
        LEFT JOIN predictions ON input_data.id = predictions.id
        WHERE predictions.id IS NULL
    """
    data = pd.read_sql(query, conn)

    if len(data) == 0:
        print("No new data, nothing to predict")
        conn.close()
        return

    print(f"New rows to predict: {len(data)}")

    model = joblib.load(MODEL_PATH)

    X = data.drop(columns=["id"])
    data["prediction"] = model.predict(X)
    data["prediction_timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    results = data[["id", "prediction", "prediction_timestamp"]]
    results.to_sql("predictions", conn, if_exists="append", index=False)
    conn.commit()

    affected = int(results["prediction"].sum())
    print(f"Saved {len(results)} predictions ({affected} affected, {len(results) - affected} not affected)")

    conn.close()


if __name__ == "__main__":
    run_batch()
