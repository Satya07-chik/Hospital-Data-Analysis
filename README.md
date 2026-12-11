# Hospital Data Analysis Project

## Overview
A beginner-friendly, end-to-end hospital operations analysis project using **synthetic sample data**. It explores patient demographics, appointments, department workload, doctor activity, visit outcomes, and consultation revenue.

> **Important:** This repository contains fictional, generated data only. It is a portfolio/demo project, not real hospital data and not a deployed hospital management system.

## Tools
- Python (Pandas, Matplotlib)
- SQL (MySQL-compatible queries)
- Power BI / Excel (dashboard build using the CSV files)

## Folder structure
```text
Hospital_Data_Analysis_Project/
├── data/
│   ├── patients.csv
│   └── appointments.csv
├── sql/
│   └── analysis_queries.sql
├── analysis.py
├── requirements.txt
└── README.md
```

## Dataset
- `patients.csv`: patient ID, anonymized sample name, gender, age, city.
- `appointments.csv`: appointment ID, patient ID, doctor, department, date, visit type, status, fee, revenue.
- 500 fictional patients and 500 fictional appointments are included.

## Run the Python analysis
1. Install Python 3.10 or later.
2. Open a terminal in this folder.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run:
   ```bash
   python analysis.py
   ```
5. The script prints key KPIs and saves charts in an `output/` folder.

## SQL
Import both CSV files into tables named `patients` and `appointments` in MySQL, then run `sql/analysis_queries.sql`.

## Power BI dashboard suggestions
Import both CSV files into Power BI Desktop. Create a relationship:
`patients[patient_id]` (one) -> `appointments[patient_id]` (many).

Suggested KPI cards:
- Total Patients
- Total Appointments
- Completed Appointments
- Completion Rate
- Total Consultation Revenue

Suggested visuals:
- Appointments by month (line chart)
- Appointments by department (bar chart)
- Appointment status distribution (donut chart)
- Revenue by department (bar chart)
- Patient age distribution (column chart)
- Visits by city (bar chart)

## Example business questions
1. Which department receives the most appointments?
2. Which doctors handle the most appointments?
3. What percentage of appointments are completed, cancelled, or no-show?
4. How does appointment volume change month to month?
5. Which departments generate the most consultation revenue?
6. Which age groups use hospital services most?

## Portfolio note
When describing this project on a resume, call it a **Hospital Data Analysis Dashboard / Portfolio Project**. Do not claim it was used by a real hospital or that it is a production system.
