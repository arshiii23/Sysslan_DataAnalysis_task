import pandas as pd
import matplotlib.pyplot as plt
import os

output_folder = "Level4_BasicAnalysis"

df = pd.read_csv(f"{output_folder}/Dataset1.csv")

df["Arrival_time"] = pd.to_datetime(
    df["Arrival_time"],
    format="%H:%M:%S",
    errors="coerce"
)

df["Departure_Time"] = pd.to_datetime(
    df["Departure_Time"],
    format="%H:%M:%S",
    errors="coerce"
)

df["Stop_Duration_Minutes"] = (
    df["Departure_Time"] - df["Arrival_time"]
).dt.total_seconds() / 60

df["Stop_Duration_Minutes"] = df["Stop_Duration_Minutes"].fillna(0)

avg_duration = (
    df.groupby("Route_Number")["Stop_Duration_Minutes"]
    .mean()
    .reset_index()
)

plt.figure(figsize=(8, 5))
plt.bar(
    avg_duration["Route_Number"].astype(str),
    avg_duration["Stop_Duration_Minutes"]
)
plt.title("Average Stop Duration by Route")
plt.xlabel("Route Number")
plt.ylabel("Minutes")
plt.tight_layout()
plt.savefig(f"{output_folder}/journey_duration.png")
plt.close()

station_traffic = (
    df["Station_Name"]
    .value_counts()
    .head(10)
)

plt.figure(figsize=(10, 5))
station_traffic.plot(kind="bar")
plt.title("Top 10 High Traffic Stations")
plt.xlabel("Station Name")
plt.ylabel("Train Stops")
plt.tight_layout()
plt.savefig(f"{output_folder}/station_traffic.png")
plt.close()

top_trains = (
    df["Train_No"]
    .value_counts()
    .head(10)
)

plt.figure(figsize=(10, 5))
top_trains.plot(kind="bar")
plt.title("Top 10 Trains By Stops")
plt.xlabel("Train Number")
plt.ylabel("Stops")
plt.tight_layout()
plt.savefig(f"{output_folder}/top_trains.png")
plt.close()

summary = {
    "Total Stations": df["Station_Name"].nunique(),
    "Total Trains": df["Train_No"].nunique(),
    "Average Stop Duration": round(
        df["Stop_Duration_Minutes"].mean(), 2
    ),
    "Most Visited Station": station_traffic.idxmax(),
    "Maximum Stops": station_traffic.max()
}

summary_df = pd.DataFrame(
    summary.items(),
    columns=["Metric", "Value"]
)

summary_df.to_csv(
    f"{output_folder}/level4_summary.csv",
    index=False
)

print("\nLEVEL 4 COMPLETED SUCCESSFULLY")
print("\nGenerated Files:")
print("journey_duration.png")
print("station_traffic.png")
print("top_trains.png")
print("level4_summary.csv")