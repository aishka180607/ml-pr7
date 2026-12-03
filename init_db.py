import sqlite3
import pandas as pd

DB_PATH = "birds.db"
FEATURES = ["height", "speed", "ac_mass", "num_engs", "phase_of_flt", "time_of_day", "sky", "birds_struck"]

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS predictions")
cursor.execute("DROP TABLE IF EXISTS input_data")

cursor.execute("""
CREATE TABLE input_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    height REAL,
    speed REAL,
    ac_mass INTEGER,
    num_engs INTEGER,
    phase_of_flt TEXT,
    time_of_day TEXT,
    sky TEXT,
    birds_struck TEXT
)
""")

cursor.execute("""
CREATE TABLE predictions (
    id INTEGER PRIMARY KEY,
    prediction INTEGER,
    prediction_timestamp TEXT,
    FOREIGN KEY (id) REFERENCES input_data(id)
)
""")

data = pd.read_csv("birds.csv", keep_default_na=False, na_values=[""])
data = data[FEATURES].dropna()
data = data.sample(200, random_state=42)

data.to_sql("input_data", conn, if_exists="append", index=False)
conn.commit()

count = cursor.execute("SELECT COUNT(*) FROM input_data").fetchone()[0]
print(f"Database {DB_PATH} created")
print(f"input_data: {count} rows")
print("predictions: 0 rows")

conn.close()
