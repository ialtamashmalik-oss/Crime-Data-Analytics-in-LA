
import pandas as pd
import numpy as np
from pathlib import Path

# Project paths
project_folder = Path(__file__).resolve().parent.parent
file_path = project_folder / "data" / "crime_data.csv"
output_folder = project_folder / "output"

output_folder.mkdir(exist_ok=True)

# Load dataset sample
df = pd.read_csv(file_path, nrows=50000)

print("Original dataset:", df.shape)

# 1. Check duplicate incident records
duplicates = df.duplicated(subset=["DR_NO"]).sum()
print("Duplicate records:", duplicates)

df = df.drop_duplicates(subset=["DR_NO"])

# 2. Convert dates
df["DATE OCC"] = pd.to_datetime(
    df["DATE OCC"], errors="coerce"
)

df["Date Rptd"] = pd.to_datetime(
    df["Date Rptd"], errors="coerce"
)

# 3. Clean victim age
df["Vict Age"] = pd.to_numeric(
    df["Vict Age"], errors="coerce"
)

df.loc[
    (df["Vict Age"] <= 0) | (df["Vict Age"] > 120),
    "Vict Age"
] = np.nan

# 4. Handle missing categorical values
columns_to_fill = [
    "AREA NAME",
    "Crm Cd Desc",
    "Vict Sex",
    "Premis Desc",
    "Status Desc"
]

for column in columns_to_fill:
    df[column] = df[column].fillna("Unknown")

# 5. Export cleaned dataset
output_file = output_folder / "cleaned_crime_data.csv"

df.to_csv(output_file, index=False)

print("\nDATA CLEANING COMPLETED!")
print("Cleaned dataset shape:", df.shape)
print("Saved file:", output_file)
print("\nMissing values after cleaning:")
print(df.isnull().sum())
