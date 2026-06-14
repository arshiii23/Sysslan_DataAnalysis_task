import pandas as pd
import os

output_folder = "Level6_Final_capstone_system"

df = pd.read_csv(
    f"{output_folder}/Dataset1.csv"
)

source = input("Enter Source Station: ").strip().upper()
destination = input("Enter Destination Station: ").strip().upper()

results = []

for train_no, group in df.groupby("Train_No"):

    stations = group["Station_Name"].str.upper().tolist()

    if source in stations and destination in stations:

        source_row = group[
            group["Station_Name"].str.upper() == source
        ].iloc[0]

        destination_row = group[
            group["Station_Name"].str.upper() == destination
        ].iloc[0]

        source_distance = float(source_row["Distance"])
        destination_distance = float(destination_row["Distance"])

        if source_distance < destination_distance:

            journey_distance = (
                destination_distance
                - source_distance
            )

            results.append([
                train_no,
                source,
                destination,
                journey_distance
            ])

result_df = pd.DataFrame(
    results,
    columns=[
        "Train_No",
        "Source",
        "Destination",
        "Journey_Distance"
    ]
)

result_file = (
    f"{output_folder}/enquiry_results.csv"
)

result_df.to_csv(
    result_file,
    index=False
)

summary_file = (
    f"{output_folder}/capstone_summary.txt"
)

with open(summary_file, "w") as file:

    file.write(
        "TRAIN ENQUIRY SYSTEM SUMMARY\n\n"
    )

    file.write(
        f"Source Station: {source}\n"
    )

    file.write(
        f"Destination Station: {destination}\n"
    )

    file.write(
        f"Direct Trains Found: {len(result_df)}\n"
    )

if len(result_df) > 0:

    print("\nDIRECT TRAINS FOUND\n")
    print(result_df)

else:

    print(
        "\nNo Direct Trains Found"
    )

print(
    "\nResults saved successfully."
)