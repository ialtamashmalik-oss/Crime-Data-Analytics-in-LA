
import pandas as pd
import sqlite3
from pathlib import Path

# Locate project folders
project_folder = Path(__file__).resolve().parent.parent

csv_file = project_folder / "output" / "cleaned_crime_data.csv"
database_file = project_folder / "output" / "crime_analytics.db"

print("Starting ETL Pipeline...")

# EXTRACT: Read cleaned CSV
df = pd.read_csv(csv_file)

print("CSV extracted successfully!")
print("Records:", len(df))

# LOAD: Connect to SQLite database
connection = sqlite3.connect(database_file)

df.to_sql(
    "crime_incidents",
    connection,
    if_exists="replace",
    index=False,
    chunksize=5000
)

# VALIDATE: Check loaded records
result = pd.read_sql_query(
    "SELECT COUNT(*) AS total_records FROM crime_incidents",
    connection
)

print("\nETL PIPELINE COMPLETED!")
print(result)

connection.close()

print("\nDatabase saved at:", database_file)
