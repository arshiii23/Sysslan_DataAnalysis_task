🚆 Level 5: Advanced Analysis and Visualization of Train Schedule Dataset

📌 Project Overview

This project focuses on performing Advanced Data Analysis and Visualization on a train schedule dataset using Pivot Tables, Cross-Tabulation, and Advanced Visualizations. The goal is to uncover deeper insights about train distribution, station activity, and route-wise traffic patterns.

The project demonstrates the use of data aggregation techniques and comparative analytics to transform raw railway schedule data into meaningful insights.


---

🎯 Objectives

Create Pivot Tables for station-wise train distribution.

Perform Cross-Tabulation analysis between routes and stations.

Generate comparative visualizations.

Discover patterns in train movement and station traffic.

Produce summary reports with key findings.



---

📂 Dataset Information

The dataset contains train route and schedule information with the following columns:

Column Name	Description

SN	Station sequence number
Train_No	Unique train number
Station_Code	Railway station code
1A	First AC seats
2A	Second AC seats
3A	Third AC seats
SL	Sleeper seats
Station_Name	Name of the station
Route_Number	Route identifier
Arrival_time	Arrival time at station
Departure_Time	Departure time from station
Distance	Distance from source station



---

🛠 Technologies Used

Python

Pandas

Matplotlib

VS Code



---

📋 Tasks Performed

Task 5.1: Pivot Table Analysis

Created a Pivot Table to analyze station-wise train distribution.

Purpose:

Identify stations with the highest train traffic.

Summarize train frequency at each station.


Output:

station_distribution_pivot.csv



---

Task 5.2: Cross-Tabulation Analysis

Created a Cross Tabulation between:

Route Number

Station Name


Purpose:

Analyze relationships between train routes and stations.

Understand route coverage across stations.


Output:

route_station_crosstab.csv



---

Task 5.3: Advanced Visualizations

Generated visual representations of:

Top 10 Stations by Train Distribution

Shows stations receiving the highest number of train visits.

Output:

train_distribution_chart.png


Route-wise Train Distribution

Compares train activity across different routes.

Output:

route_comparison_chart.png



---

Task 5.4: Advanced Insights Summary

Generated a report containing:

Total Stations

Total Routes

Total Trains

Most Active Station

Maximum Train Count


Output:

level5_summary.csv



---

📊 Output Files Generated

File Name	Description

station_distribution_pivot.csv	Station-wise train distribution
route_station_crosstab.csv	Route and station relationship analysis
train_distribution_chart.png	Top station distribution chart
route_comparison_chart.png	Route-wise comparison chart
level5_summary.csv	Summary of advanced insights



---

📁 Project Structure

SYSSLAN_IT_TASKS
│
└── Level5_AdvanceAnalysis
    │
    ├── Dataset1.csv
    ├── main.py
    ├── station_distribution_pivot.csv
    ├── route_station_crosstab.csv
    ├── train_distribution_chart.png
    ├── route_comparison_chart.png
    ├── level5_summary.csv
    └── README.md


---

▶️ How to Run

Step 1: Clone the Repository

git clone <repository-link>

Step 2: Navigate to the Project Folder

cd Level5_AdvanceAnalysis

Step 3: Install Required Libraries

pip install pandas matplotlib

Step 4: Run the Program

python main.py


---

📈 Expected Results

After successful execution:

Station-wise train distribution will be calculated.

Route and station relationships will be analyzed.

Advanced visualizations will be generated.

Comparative route analysis will be completed.

Summary insights report will be created automatically.



---

🔍 Key Insights Generated

Most active railway stations.

Route-wise train distribution.

Station traffic patterns.

Route coverage across stations.

Overall train network statistics.



---

💡 Skills Demonstrated

Advanced Data Analysis

Pivot Tables

Cross-Tabulation Analysis

Data Aggregation

Comparative Analytics

Data Visualization

Pandas Data Manipulation

Insight Generation



---

🚀 Future Enhancements

Interactive dashboard using Streamlit or Power BI.

Route performance analytics.

Delay prediction system.

Passenger traffic forecasting.

Railway network optimization analysis.



---

👨‍💻 Author
Arsheen Shaikh
Data Science Internship Project – Level 5: Advanced Analysis and Visualization
---
