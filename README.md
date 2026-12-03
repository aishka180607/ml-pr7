# Batch Prediction Pipeline - Bird Strikes

Practical Task 7. In this project I built a batch prediction pipeline. It reads bird strike reports from a database, runs the trained ML model on them, saves predictions back into the database and runs automatically every 5 minutes.

## About the model

I used the model from Practical Task 6. It is a Gradient Boosting classifier trained on the FAA Wildlife Strike dataset (birds dataset from OpenIntro). It predicts if a bird strike affected the flight:

1. 1 - affected (precautionary landing, aborted take-off, engine shut down or other)
2. 0 - not affected

The model is saved in `model.joblib` together with preprocessing (StandardScaler and OneHotEncoder), so it can take raw features.

## How the pipeline works

```
input_data table  ->  batch_predict.py (model.joblib)  ->  predictions table
        ^                                                        |
        |______________ scheduler.py runs it every 5 minutes ____|
```

1. `init_db.py` creates the database and loads 200 bird strike reports into `input_data`
2. `batch_predict.py` reads rows that do not have a prediction yet, loads the model, makes predictions and writes them into `predictions`
3. `scheduler.py` runs `batch_predict.py` automatically every 5 minutes
4. `add_new_data.py` adds 10 new reports to simulate new data coming into the system. On the next scheduled run they get predicted
5. `show_results.py` shows what is in the database

Only new rows are predicted, so the same row is never predicted twice.

## Database

I used SQLite because it is built into Python and the database is just one file `birds.db`.

Table `input_data`:

1. `id` - primary key
2. `height` - height of the aircraft in feet
3. `speed` - speed in knots
4. `ac_mass` - aircraft mass class (1 - 5)
5. `num_engs` - number of engines
6. `phase_of_flt` - phase of flight (Take-off run, Climb, Approach...)
7. `time_of_day` - Day, Night, Dawn or Dusk
8. `sky` - No Cloud, Some Cloud or Overcast
9. `birds_struck` - number of birds struck (1, 2-10, 11-100, Over 100)

Table `predictions`:

1. `id` - same id as in `input_data`
2. `prediction` - 0 or 1
3. `prediction_timestamp` - when the prediction was made

## Project structure

1. `init_db.py` - creates the database and tables
2. `batch_predict.py` - batch prediction script
3. `scheduler.py` - runs the batch prediction every 5 minutes
4. `add_new_data.py` - adds new rows to test the pipeline
5. `show_results.py` - prints the tables
6. `model.joblib` - trained model from Practical Task 6
7. `birds.csv` - dataset
8. `birds.db` - SQLite database with both tables
9. `screenshots/` - screenshots of the results
10. `requirements.txt` - libraries
11. `README.md` - this file

## How to run

1. Create and activate virtual environment:
```
python3 -m venv venv
source venv/bin/activate
```
2. Install libraries:
```
pip install -r requirements.txt
```
3. Create the database:
```
python init_db.py
```
4. Start the scheduler (first run happens right away, then every 5 minutes):
```
python scheduler.py
```
5. In another terminal add new data and wait for the next run:
```
python add_new_data.py
```
6. Check the results:
```
python show_results.py
```

## Results

I started the scheduler, then after the first run I added 10 new rows with `add_new_data.py`.

1. 16:22 - first run, 200 rows were predicted (57 affected, 143 not affected)
2. 16:28 - the scheduler started automatically after 5 minutes and predicted only the 10 new rows
3. 16:33 - next automatic run, there was no new data so nothing was predicted

![Scheduler runs](screenshots/scheduler_runs.png)

After that `show_results.py` shows that every row in `input_data` has a prediction in `predictions` table with the time of the prediction:

![Database results](screenshots/database_results.png)

## Scheduling with cron (other option)

Instead of `scheduler.py` the batch script can be run by cron. Open crontab with `crontab -e` and add this line (change the path to your folder):
```
*/5 * * * * cd /path/to/project && venv/bin/python batch_predict.py >> batch.log 2>&1
```
`*/5 * * * *` means every 5 minutes. The output of every run is saved in `batch.log`.
