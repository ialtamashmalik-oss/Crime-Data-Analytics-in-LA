
import sqlite3
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
database_file = project_folder / "output" / "crime_analytics.db"

connection = sqlite3.connect(database_file)
cursor = connection.cursor()

queries = {
    "Top 10 Crime Types": """
        SELECT "Crm Cd Desc", COUNT(*) AS total_crimes
        FROM crime_incidents
        GROUP BY "Crm Cd Desc"
        ORDER BY total_crimes DESC
        LIMIT 10
    """,

    "Crimes by Area": """
        SELECT "AREA NAME", COUNT(*) AS total_crimes
        FROM crime_incidents
        GROUP BY "AREA NAME"
        ORDER BY total_crimes DESC
    """,

    "Case Status Analysis": """
        SELECT "Status Desc", COUNT(*) AS total_cases
        FROM crime_incidents
        GROUP BY "Status Desc"
        ORDER BY total_cases DESC
    """,

    "Average Victim Age": """
        SELECT "Crm Cd Desc", ROUND(AVG("Vict Age"), 2)
        FROM crime_incidents
        WHERE "Vict Age" IS NOT NULL
        GROUP BY "Crm Cd Desc"
        ORDER BY AVG("Vict Age") DESC
    """,

    "Monthly Crime Trends": """
        SELECT strftime('%Y-%m', "DATE OCC"), COUNT(*)
        FROM crime_incidents
        WHERE "DATE OCC" IS NOT NULL
        GROUP BY strftime('%Y-%m', "DATE OCC")
        ORDER BY 1
    """
}

for title, query in queries.items():
    print("\n" + "=" * 50)
    print(title)
    print("=" * 50)

    cursor.execute(query)

    for row in cursor.fetchall():
        print(row)

connection.close()

print("\nALL SQL QUERIES EXECUTED SUCCESSFULLY!")
