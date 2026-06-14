🚆 Level 4: Basic Analysis and Visualization of Train Schedule Dataset

📌 Project Overview

This project focuses on performing Basic Data Analysis and Visualization on a train schedule dataset. The objective is to analyze train stop durations, identify high-traffic stations, and generate visual insights that help understand train movement patterns and station activity.

The project uses Python, Pandas, and Matplotlib to perform exploratory data analysis (EDA) and create visual representations of key findings.


---

🎯 Objectives

Analyze train stop durations.

Identify high-traffic railway stations.

Determine trains with the highest number of stops.

Create visualizations for better understanding of the dataset.

Generate a summary report containing key insights.



---

📂 Dataset Information

The dataset contains train schedule information with the following columns:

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
Arrival_time	Train arrival time
Departure_Time	Train departure time
Distance	Distance from source station



---

🛠 Technologies Used

Python
Pandas
Matplotlib
VS Code

---

📋 Tasks Performed

Task 4.1: Analyze Stop Duration

Converted arrival and departure times into datetime format.

Calculated stop duration at each station.

Computed average stop duration for each route.


Task 4.2: Identify High-Traffic Stations

Counted station occurrences in the dataset.

Identified the top 10 stations with the highest train traffic.


Task 4.3: Create Visualizations

Generated the following charts:

Average Stop Duration by Route

Displays average halt time across different train routes.


Top 10 High Traffic Stations

Shows stations with the highest number of train stops.


Top 10 Trains by Number of Stops

Highlights trains that stop at the largest number of stations.


Task 4.4: Generate Summary Report

Created a summary report containing:

Total stations

Total trains

Average stop duration

Most visited station

Maximum number of train stops



---

📊 Output Files Generated

File Name	Description

journey_duration.png --	Average stop duration visualization
station_traffic.png	-- High-traffic station chart
top_trains.png -- Top trains by stops chart
level4_summary.csv -- Analysis summary report



---

📁 Project Structure

SYSSLAN_IT_TASKS
│
└── Level4_BasicAnalysis
    │
    ├── Dataset1.csv
    ├── main.py
    ├── journey_duration.png
    ├── station_traffic.png
    ├── top_trains.png
    ├── level4_summary.csv
    └── README.md


---

▶️ How to Run

Step 1: Clone the Repository

git clone <repository-link>

Step 2: Navigate to Project Folder

cd Level4_BasicAnalysis

Step 3: Install Required Libraries

pip install pandas matplotlib

Step 4: Run the Program

python main.py


---

📈 Expected Results

After successful execution:

Stop durations will be calculated.

High-traffic stations will be identified.

Top trains by number of stops will be analyzed.

Three visualization charts will be generated.

A summary report will be created automatically.



---

🔍 Key Insights Generated

Stations receiving the highest train traffic.

Trains with the maximum number of stops.

Average halt duration across routes.

Overall dataset statistics.



---

💡 Skills Demonstrated

Exploratory Data Analysis (EDA)

Data Cleaning and Preparation

Time-Series Data Handling

Data Visualization

Statistical Summary Generation

Pandas Data Manipulation

Matplotlib Chart Creation



---

🚀 Future Enhancements

Interactive dashboard using Streamlit or Power BI.

Route-wise performance analysis.

Peak traffic station detection.

Train delay analysis.

Advanced railway network analytics.

---

👨‍💻 Author
Arsheen Shaikh
Data Science Internship Project – Level 4: Basic Analysis and Visualization
---
