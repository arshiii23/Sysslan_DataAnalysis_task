🚆 Level 6: Final Capstone System – Interactive Train Enquiry System

📌 Project Overview

This project is the final capstone of the Train Schedule Analysis Internship. The objective is to develop an Interactive Train Enquiry System that allows users to search for direct trains between a source and destination station using a train schedule dataset.

The system processes train route data, validates station order, calculates journey distance, and displays all available direct trains between the selected stations.

This project demonstrates practical application of Python programming, data lookup, user input handling, and route analysis.


---

🎯 Objectives

Build an interactive train enquiry system.

Accept source and destination stations from the user.

Search all available trains.

Identify direct trains between selected stations.

Validate route order using distance information.

Calculate estimated journey distance.

Save search results and summary reports.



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
Arrival_time	Arrival time at station
Departure_Time	Departure time from station
Distance	Distance from source station



---

🛠 Technologies Used

Python
Pandas
VS Code
CSV File Handling

---

📋 Features Implemented

Direct Train Search

Users can enter:

Source Station

Destination Station


The system searches all train routes and identifies trains that pass through both stations.


---

Route Validation

The system verifies that:

Source station exists.

Destination station exists.

Source station appears before destination station.


Validation is performed using the Distance column.


---

Journey Distance Calculation

The system calculates:

Journey Distance = Destination Distance - Source Distance

This provides an estimated travel distance between the selected stations.


---

Result Storage

The enquiry results are automatically saved to a CSV file for future reference.


---

📊 Output Files Generated

File Name	Description

enquiry_results.csv	Direct train search results
capstone_summary.txt	Summary of enquiry session



---

📁 Project Structure

SYSSLAN_IT_TASKS
│
└── Level6_Final_capstone_system
    │
    ├── Dataset1.csv
    ├── main.py
    ├── enquiry_results.csv
    ├── capstone_summary.txt
    └── README.md


---

▶️ How to Run

Step 1: Clone the Repository

git clone <repository-link>

Step 2: Navigate to Project Folder

cd Level6_Final_capstone_system

Step 3: Install Required Libraries

pip install pandas

Step 4: Run the Program

python main.py


---

💻 Example Usage

User Input

Enter Source Station: PANVEL
Enter Destination Station: PUNE JN.

Output

DIRECT TRAINS FOUND

Train_No  Source   Destination  Journey_Distance
128       PANVEL   PUNE JN.     120
107       PANVEL   PUNE JN.     120


---

📈 Expected Results

After execution:

Direct trains between source and destination will be identified.

Route validation will be performed.

Journey distance will be calculated.

Results will be displayed to the user.

Search results will be saved automatically.



---

🔍 Key Concepts Used

Data Lookup

Searches train records efficiently using Pandas filtering and grouping.

Route Validation

Ensures correct travel direction using station distance values.

User Interaction

Accepts user input dynamically to perform train searches.

Data Persistence

Stores outputs in CSV and text files for future analysis.


---

💡 Skills Demonstrated

Python Programming

Pandas Data Analysis

User Input Handling

Data Lookup Techniques

Route Validation Logic

CSV File Processing

Capstone Project Development

Problem Solving



---

🚀 Future Enhancements

Estimated travel time calculation.

Train arrival and departure schedule display.

Multiple train route recommendations.

Graphical User Interface (GUI) using Tkinter.

Web-based train enquiry portal using Streamlit.

Train delay prediction system.

Station auto-suggestion feature.



---

🎓 Learning Outcomes

Through this project, the following skills were developed:

Building end-to-end Python applications.

Working with real-world transportation datasets.

Performing route and distance analysis.

Implementing interactive command-line systems.

Managing and exporting analytical results.



---

👨‍💻 Author
Arsheen Shaikh
Data Science Internship Project – Level 6: Final Capstone System
---
