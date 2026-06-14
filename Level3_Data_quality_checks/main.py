import pandas as pd
import os

output_folder = "Level3_Data_quality_checks"
os.makedirs(output_folder, exist_ok=True)

df = pd.read_csv(
    f"{output_folder}/Dataset1.csv"
)

print("\nDATASET SHAPE BEFORE CLEANING")
print(df.shape)

print("\nMISSING VALUES")
print(df.isnull().sum())

numeric_cols = ["1A", "2A", "3A", "SL", "Distance"]

for col in numeric_cols:
    if col in df.columns:
        df[col] = df[col].fillna(df[col].median())

text_cols = [
    "Station_Code",
    "Station_Name",
    "Route_Number",
    "Arrival_time",
    "Departure_Time"
]

for col in text_cols:
    if col in df.columns:
        df[col] = df[col].fillna("Unknown")

duplicate_count = df.duplicated().sum()

print("\nDUPLICATE RECORDS FOUND")
print(duplicate_count)

df = df.drop_duplicates()

df["Distance"] = pd.to_numeric(df["Distance"], errors="coerce")

df = df.sort_values(
    by=["Train_No", "Distance"]
)

station_order_check = []

for train_no, group in df.groupby("Train_No"):
    if group["Distance"].is_monotonic_increasing:
        station_order_check.append(
            [train_no, "Correct"]
        )
    else:
        station_order_check.append(
            [train_no, "Incorrect"]
        )

station_order_df = pd.DataFrame(
    station_order_check,
    columns=["Train_No", "Station_Order_Status"]
)

cleaned_file = f"{output_folder}/verified_train_dataset.csv"

df.to_csv(
    cleaned_file,
    index=False
)

station_order_df.to_csv(
    f"{output_folder}/station_order_report.csv",
    index=False
)

summary = {
    "Rows Before Cleaning": len(pd.read_csv(f"{output_folder}/Dataset1.csv")),
    "Rows After Cleaning": len(df),
    "Duplicates Removed": duplicate_count,
    "Missing Values Remaining": int(df.isnull().sum().sum())
}

summary_df = pd.DataFrame(
    summary.items(),
    columns=["Metric", "Value"]
)

summary_df.to_csv(
    f"{output_folder}/cleaning_summary.csv",
    index=False
)

print("\nLEVEL 3 COMPLETED SUCCESSFULLY")

print("\nFILES GENERATED")

print(cleaned_file)
print(f"{output_folder}/station_order_report.csv")
print(f"{output_folder}/cleaning_summary.csv")