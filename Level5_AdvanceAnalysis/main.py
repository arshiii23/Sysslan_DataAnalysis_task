import pandas as pd
import matplotlib.pyplot as plt
import os

output_folder = "Level5_AdvanceAnalysis"

df = pd.read_csv(f"{output_folder}/Dataset1.csv")

pivot_table = pd.pivot_table(
    df,
    values="Train_No",
    index="Station_Name",
    aggfunc="count"
)

pivot_table.columns = ["Train_Count"]

pivot_table.to_csv(
    f"{output_folder}/station_distribution_pivot.csv"
)

crosstab = pd.crosstab(
    df["Route_Number"],
    df["Station_Name"]
)

crosstab.to_csv(
    f"{output_folder}/route_station_crosstab.csv"
)

top_stations = (
    pivot_table
    .sort_values(
        by="Train_Count",
        ascending=False
    )
    .head(10)
)

plt.figure(figsize=(10, 5))
plt.bar(
    top_stations.index,
    top_stations["Train_Count"]
)
plt.xticks(rotation=45)
plt.title("Top 10 Stations by Train Distribution")
plt.xlabel("Station")
plt.ylabel("Train Count")
plt.tight_layout()
plt.savefig(
    f"{output_folder}/train_distribution_chart.png"
)
plt.close()

route_distribution = (
    df.groupby("Route_Number")["Train_No"]
    .count()
)

plt.figure(figsize=(8, 5))
route_distribution.plot(kind="bar")
plt.title("Route Wise Train Distribution")
plt.xlabel("Route Number")
plt.ylabel("Train Records")
plt.tight_layout()
plt.savefig(
    f"{output_folder}/route_comparison_chart.png"
)
plt.close()

summary = {
    "Total Stations":
        df["Station_Name"].nunique(),

    "Total Routes":
        df["Route_Number"].nunique(),

    "Total Trains":
        df["Train_No"].nunique(),

    "Most Active Station":
        top_stations.index[0],

    "Maximum Train Count":
        int(top_stations["Train_Count"].max())
}

summary_df = pd.DataFrame(
    summary.items(),
    columns=["Metric", "Value"]
)

summary_df.to_csv(
    f"{output_folder}/level5_summary.csv",
    index=False
)

print("\nLEVEL 5 COMPLETED SUCCESSFULLY")
print("\nGenerated Files:")
print("station_distribution_pivot.csv")
print("route_station_crosstab.csv")
print("train_distribution_chart.png")
print("route_comparison_chart.png")
print("level5_summary.csv")