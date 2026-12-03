import sqlite3
import pandas as pd

DB_PATH = "birds.db"

conn = sqlite3.connect(DB_PATH)

total_input = conn.execute("SELECT COUNT(*) FROM input_data").fetchone()[0]
total_pred = conn.execute("SELECT COUNT(*) FROM predictions").fetchone()[0]
print(f"input_data: {total_input} rows")
print(f"predictions: {total_pred} rows")

print("\nPredictions by run:")
runs = pd.read_sql("""
    SELECT prediction_timestamp, COUNT(*) AS rows, SUM(prediction) AS affected
    FROM predictions
    GROUP BY prediction_timestamp
    ORDER BY prediction_timestamp
""", conn)
print(runs.to_string(index=False))

print("\nLast 10 predictions:")
last = pd.read_sql("""
    SELECT input_data.id, phase_of_flt, height, speed, time_of_day, birds_struck,
           prediction, prediction_timestamp
    FROM input_data
    JOIN predictions ON input_data.id = predictions.id
    ORDER BY input_data.id DESC
    LIMIT 10
""", conn)
print(last.to_string(index=False))

conn.close()
