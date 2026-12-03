import time

import schedule

from batch_predict import run_batch

INTERVAL_MINUTES = 5

print(f"Scheduler started: batch prediction runs every {INTERVAL_MINUTES} minutes")
print("Press Ctrl+C to stop")

run_batch()
schedule.every(INTERVAL_MINUTES).minutes.do(run_batch)

while True:
    schedule.run_pending()
    time.sleep(1)
