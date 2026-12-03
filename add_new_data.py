import sqlite3
import pandas as pd

DB_PATH = "birds.db"
FEATURES = ["height", "speed", "ac_mass", "num_engs", "phase_of_flt", "time_of_day", "sky", "birds_struck"]
N_NEW_ROWS = 10

data = pd.read_csv("birds.csv", keep_default_na=False, na_values=[""])
new_data = data[FEATURES].dropna().sample(N_NEW_ROWS)

conn = sqlite3.connect(DB_PATH)
new_data.to_sql("input_data", conn, if_exists="append", index=False)
conn.commit()

count = conn.execute("SELECT COUNT(*) FROM input_data").fetchone()[0]
print(f"Added {N_NEW_ROWS} new rows, input_data now has {count} rows")

conn.close()
