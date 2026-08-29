# Transaction Analytics Dashboard

## Project Overview
The **Transaction Analytics Dashboard** is an end-to-end Business Intelligence (BI) application built with Python, SQL, Plotly, and Streamlit. 

The application extracts clean transaction records from a relational database, performs real-time data transformations, computes essential operational key performance indicators (KPIs), and visualizes trends through an interactive, executive-grade web dashboard[cite: 1, 2].

---

## Project Objective
The primary objective of this project is to give stakeholders, operations teams, and financial analysts real-time visibility into payment pipelines and transaction performance. It enables quick identification of anomalies, performance bottlenecks, and pattern shifts by monitoring:

- **Transaction Volume & Monetary Value:** Tracking daily volume flow and total revenue turnover.
- **Success vs. Failure Rates:** Monitoring gateway reliability and system health.
- **Latency & System Performance:** Detecting processing delays across network endpoints.
- **Transaction Distribution:** Auditing transaction methods and payment types.

---

## 📊 Dashboard Visualizations & Analytics

### 1. Executive Overview & Real-Time KPIs
Real-time tracking of total transaction volumes, gross financial throughput, success/failure rates, and network processing latency.
![Executive Overview](images/dashboard_overview.png)

### 2. Transaction Status & Volume Distribution
Visual breakdown of completed vs. failed transactions alongside comparative volume across Deposit, Transfer, and Withdrawal streams.
| Status Distribution | Type Distribution |
| :---: | :---: |
| ![Status Distribution](images/status_distribution.png) | ![Type Distribution](images/type_distribution.png) |

### 3. Daily Transaction Trends
Time-series volume monitoring across all active processing windows.
![Daily Transaction Trend](images/daily_trend.png)

### 4. Interactive Transaction Audit Table
Searchable data grid enabling lookup by Transaction ID, sender/receiver accounts, timestamps, and settlement status.
![Transaction Data Table](images/data_table.png)

---

## Tools & Technologies
- **Language:** Python
- **Database & Querying:** SQL / MySQL
- **Data Manipulation:** Pandas
- **Data Visualization:** Plotly
- **Web App Framework:** Streamlit[cite: 1]
- **Version Control:** Git & GitHub[cite: 1]

---

## Project Features

### 1. Data Engineering & Transformation
- Automated data extraction pipeline connected to the backend database[cite: 1].
- Data cleaning and type validation for date formats and categorical fields[cite: 1, 2].

### 2. KPI Monitoring Cards
- **Total Transactions & Volume:** Aggregate transaction counts and dollar volume[cite: 1, 2].
- **Gateway Reliability:** Real-time counts of successful vs. failed payments and failure percentages[cite: 1, 2].
- **Latency Tracking:** Real-time average latency in milliseconds (ms)[cite: 1, 2].

### 3. Interactive Analytics & Dashboarding
- **Dynamic Sidebar Filters:** Slice and drill down by custom start/end date ranges and transaction types[cite: 1, 2].
- **Interactive Visualizations:**
  - *Transaction Status Distribution* (Donut/Pie analysis)[cite: 2].
  - *Transaction Type Breakdown* (Distribution charts)[cite: 2].
  - *Daily Volume & Revenue Trends* (Interactive time-series line chart)[cite: 1, 2].
- **Searchable Audit Table:** Containerized search bar enabling instant keyword and Transaction ID matching with clean table formatting[cite: 1, 2].

---

## Project Structure

```plaintext
BI_App/
│
├── Config/
│   └── database.py
│
├── Dashboard/
│   ├── Kpi_Calculation.py
│   ├── charts.py
│   └── test_dashboard.py
│
├── ETL/
│   └── data_transformation.py
│
├── Pipeline/
│   └── run_pipeline.py
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md