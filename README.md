# Trade Logistics Intelligence Dashboard

## Project Overview

The Trade Logistics Intelligence Dashboard is a data analysis project that explores a logistics shipment dataset to identify operational trends, customer patterns, and delivery performance.

Using Python, Pandas, PostgreSQL, SQLAlchemy, and Matplotlib, the project demonstrates an end-to-end data analytics workflow—from data extraction and transformation to database loading, exploratory analysis, visualization, and business insight generation.

The goal of the project is to show how data can be transformed into meaningful insights that support logistics and supply chain decision-making.

---

## Objectives

- Explore and understand a logistics shipment dataset.
- Clean and prepare the data for analysis.
- Identify shipment trends and customer patterns.
- Evaluate delivery performance.
- Produce visualizations to communicate business insights.
- Demonstrate practical data analysis skills using Python.

---

## Dataset

**Source:** Kaggle

**Dataset Name:** Logistics Classification Dataset

The dataset contains **1,000 shipment records**, including:

- Shipment ID
- Origin City
- Destination City
- Shipment Type
- Weight (kg)
- Distance (km)
- Customer Segment
- On-Time Delivery Status

The original dataset contained Turkish category labels, which were translated into English during the data cleaning process to improve readability.
---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- SQLAlchemy
- Jupyter Notebook
- Git & GitHub
- PostgreSQL
- psycopg2
- python-dotenv


---

## Project Structure

```text
trade-logistics-intelligence-dashboard/

│
trade-logistics-intelligence-dashboard/

│
├── data/
│   └── raw/
│       └── logistics_classification_dataset.csv
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   └── trade_logistics_analysis.ipynb
│
├── scripts/
│   ├── database_connection.py
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── test_extract.py
│   ├── test_transform.py
│   └── data_quality_check.py
│
├── sql/
│
├── images/
│
├── README.md
└── requirements.txt
```

## ETL Workflow

The project includes a simple ETL (Extract, Transform, Load) pipeline built with Python.

### Extract
- Reads the raw logistics dataset from the `data/raw` directory.

### Transform
- Removes duplicate records.
- Translates shipment types from Turkish to English.
- Translates customer segments from Turkish to English.
- Converts delivery status from numeric values (`1` and `0`) to `On Time` and `Late`.

### Load
- Loads the transformed dataset into a PostgreSQL database using SQLAlchemy.
## Exploratory Data Analysis
The project investigates several business questions, including:

- Which shipment method is used most frequently?
- Which customer segment generates the most shipments?
- How are shipment weights distributed?
- How are shipment distances distributed?
- What percentage of shipments are delivered on time?
- Does transport method affect delivery performance?
- Which cities generate the highest shipment volumes?
- Which cities receive the highest shipment volumes?
- Does shipment weight influence delivery performance?



## Key Findings
- Road transport was the most commonly used shipment method.
- Individual customers generated the majority of shipments.
- The average shipment weight was approximately 1,037 kg.
- The average shipment distance was approximately 995 km.
- Approximately 84% of shipments were delivered on time.
- Road and sea transport achieved slightly higher on-time delivery rates than air transport.
- Shipment weight showed little relationship with delivery performance.
- Origin and destination city analysis identified the busiest shipment   locations within the dataset.
---

## Sample
![alt text](image.png) ![alt text](image-1.png)

## How to Run the Project

1. Clone the repository.
git clone https://github.com/odirile25/trade-logistics-intelligence-dashboard.git

2. Navigate to the project directory.
cd trade-logistics-intelligence-dashboard

3. Create and activate a virtual environment.
python -m venv .venv
Windows:

.venv\Scripts\activate

4. Install the required packages.
pip install -r requirements.txt

5. Launch Jupyter Notebook.
jupyter notebook

6. Open:
notebooks/02_trade_logistics_analysis.ipynb

Run the ETL pipeline

python scripts/load.py

## Future Improvements

Possible enhancements for future versions include:

- Perform SQL-based analytical queries.
- Build an interactive Power BI dashboard.
- Develop a Streamlit dashboard.
- Containerize the application with Docker.
- Automate the ETL pipeline with scheduled execution.
## Author

**Odirile Lekalakala**
GitHub: https://github.com/odirile25
Aspiring Data Analyst | Software Engineering Graduate | Python & SQL Enthusiast