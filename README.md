# LA Crime Data Analytics -- Basic Data Processing & ETL

## 1. Project Overview

This project demonstrates a basic data-processing and ETL (Extract,
Transform, Load) workflow using a sample of Los Angeles crime data.
Python is used to inspect and clean the data, SQLite is used to store
the cleaned records, and SQL queries are used to explore selected crime
patterns.

## 2. Project Objectives

-   Inspect a crime dataset and understand its structure.
-   Clean selected data-quality issues using Python.
-   Export the cleaned records to a CSV file.
-   Load the cleaned data into a SQLite database.
-   Run SQL queries to summarize crime categories, LAPD areas, case
    statuses, victim age, and monthly trends.

## 3. Dataset and Scope

-   Input file used: `data/crime_data.csv` (copied from the selected
    source file `export (4).csv`).
-   Processing scope: the first 50,000 rows are loaded by the cleaning
    script.
-   The results therefore describe the processed sample only; they
    should not be presented as findings for the entire original dataset.
-   The source file is retained separately from the cleaned output.

## 4. Tools and Technologies

-   Python 3.12.7
-   Pandas 2.2.2
-   NumPy 1.26.4
-   SQLite (through Python's built-in `sqlite3` module)
-   Visual Studio Code
-   OpenProject for task tracking

## 5. Project Folder Structure

``` text
LA_Crime_Analytics_Project/
├── data/
│   └── crime_data.csv
├── output/
│   ├── cleaned_crime_data.csv
│   └── crime_analytics.db
├── scripts/
│   ├── data_cleaning.py
│   ├── etl_pipeline.py
│   └── run_sql_analysis.py
├── sql/
│   └── analysis_queries.sql
├── README.md
└── requirements.txt
```

## 6. Data Cleaning

The `scripts/data_cleaning.py` script: 1. Reads the first 50,000 rows
from the input CSV. 2. Checks for duplicate incident numbers (`DR_NO`)
and removes duplicate values based on that field. 3. Converts `DATE OCC`
and `Date Rptd` to date/time values, coercing invalid values to missing
values. 4. Converts `Vict Age` to a numeric value and treats values less
than or equal to 0 or greater than 120 as missing. 5. Replaces missing
values with `Unknown` in selected descriptive columns: `AREA NAME`,
`Crm Cd Desc`, `Vict Sex`, `Premis Desc`, and `Status Desc`. 6. Saves
the cleaned records to `output/cleaned_crime_data.csv`.

This is a basic cleaning workflow. It does not claim that every possible
data-quality issue in every column has been resolved.

## 7. ETL Process

The `scripts/etl_pipeline.py` script performs the following: -
**Extract:** reads `output/cleaned_crime_data.csv`. - **Transform:**
uses the cleaned dataset produced by the cleaning step. - **Load:**
writes the records into a SQLite database at
`output/crime_analytics.db`, in a table named `crime_incidents`. -
**Validation:** runs `SELECT COUNT(*)` against the table to confirm the
number of loaded records.

The completed run reported 50,000 records in the SQLite table.

## 8. SQL Analysis

The SQL statements are stored in `sql/analysis_queries.sql` and are
executed by `scripts/run_sql_analysis.py`.

The five analyses are: 1. Top 10 most frequently reported crime
descriptions in the processed sample. 2. Number of records by LAPD area.
3. Number of records by case status description. 4. Average victim age
by crime description, excluding missing victim ages. 5. Monthly incident
counts based on `DATE OCC`.

The queries produce summaries. Specific rankings or numerical findings
should be reported only from the actual query output.

## 9. How to Run the Project

Run the commands from the project root folder in PowerShell. If `python`
is not recognized in the terminal, use the full Anaconda Python path
shown below.

``` powershell
& "C:\Users\ialta\anaconda3\python.exe" ".\scripts\data_cleaning.py"
& "C:\Users\ialta\anaconda3\python.exe" ".\scripts\etl_pipeline.py"
& "C:\Users\ialta\anaconda3\python.exe" ".\scripts\run_sql_analysis.py"
```

Run the scripts in this order: 1. `data_cleaning.py` 2.
`etl_pipeline.py` 3. `run_sql_analysis.py`

The cleaning step creates the cleaned CSV. The ETL step
creates/refreshes the SQLite database table. The SQL analysis step reads
the database and displays the query results.

## 10. Output Files

-   `output/cleaned_crime_data.csv` -- cleaned sample exported from
    Python.
-   `output/crime_analytics.db` -- SQLite database containing the
    `crime_incidents` table.

## 11. Limitations

-   Only the first 50,000 rows of the selected CSV file are processed.
-   The sample is not described as random or statistically
    representative.
-   The cleaning rules are limited to the checks implemented in the
    script.
-   The project demonstrates a basic ETL and SQL workflow; it is not a
    predictive model or a complete crime-statistics study.

## 12. Conclusion

The project demonstrates a basic end-to-end data workflow: reading a CSV
file, cleaning selected fields with Python, storing the processed
records in SQLite, validating the load, and using SQL aggregations to
explore the data.
