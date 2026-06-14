🚆 Level 3: Data Quality Checks for Train Schedule Dataset

📌 Project Overview

This project focuses on performing Data Quality Checks on a train schedule dataset. The objective is to clean, validate, and prepare the dataset for further analysis by handling missing values, removing duplicate records, verifying station order, and generating a verified dataset.

Data quality is a crucial step in the data analysis pipeline because inaccurate or inconsistent data can lead to misleading insights and incorrect conclusions.


---

🎯 Objectives

Identify and handle missing values.

Detect and remove duplicate records.

Verify the correctness of station order within train routes.

Generate a cleaned and validated dataset.

Create summary reports for data quality assessment.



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
Distance	Distance covered from source station



---

🛠 Technologies Used

Python
Pandas
VS Code
---

📋 Tasks Performed

Task 3.1: Handle Missing Values

Checked the dataset for missing values.

Filled missing numerical values using median values.

Filled missing categorical values with "Unknown".


Task 3.2: Remove Duplicate Records

Identified duplicate records.

Removed duplicate rows to improve data consistency.


Task 3.3: Verify Station Order

Converted the Distance column into numeric format.

Sorted records by Train Number and Distance.

Verified that station distances increase progressively within each train route.


Task 3.4: Save Verified Dataset

Generated:

Verified Train Dataset

Station Order Validation Report

Data Cleaning Summary Report



---

📊 Output Files Generated

File Name	Description

verified_train_dataset.csv	Cleaned and validated dataset
station_order_report.csv	Route station order validation report
cleaning_summary.csv	Data cleaning statistics and summary



---

📁 Project Structure

SYSSLAN_IT_TASKS
│
└── Level3_Data_quality_checks
    │
    ├── Dataset1.csv
    ├── main.py
    ├── verified_train_dataset.csv
    ├── station_order_report.csv
    ├── cleaning_summary.csv
    └── README.md


---

▶️ How to Run

Step 1: Clone the Repository

git clone <repository-link>

Step 2: Navigate to Project Folder

cd Level3_Data_quality_checks

Step 3: Install Required Libraries

pip install pandas

Step 4: Run the Program

python main.py


---

📈 Expected Results

After execution:

Missing values will be handled.

Duplicate records will be removed.

Station order will be validated.

Cleaned dataset will be generated.

Summary reports will be created automatically.



---

💡 Key Learnings

Data Cleaning Techniques

Missing Value Treatment

Duplicate Record Detection

Data Validation

Train Route Verification

Data Quality Assessment

Working with Pandas



---

🚀 Future Enhancements

Automated anomaly detection.

Route consistency validation.

Data quality dashboard.

Integration with visualization modules.

Real-time train schedule validation.



---

👨‍💻 Author
Arsheen Shaikh
Data Science Internship Project – Level 3: Data Quality Checks
---
