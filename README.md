# Trade Logistics Intelligence Dashboard

## Project Overview

The Trade Logistics Intelligence Dashboard is a data analysis project that explores a logistics shipment dataset to identify operational trends, customer patterns, and delivery performance.

Using Python, Pandas, and Matplotlib, the project demonstrates the complete data analysis workflow—from data exploration and cleaning to visualization and business insight generation.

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

---

## Project Structure

```text
trade-logistics-intelligence-dashboard/

│
├── data/
│   ├── raw/
│   ├── cleaned/
│   └── processed/
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   └── trade_logistics_analysis.ipynb
│
├── sql/
│
├── reports/
│
├── images/
│
├── README.md
└── requirements.txt
```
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

## Future Improvements

Possible enhancements for future versions include:

- Building an interactive Power BI dashboard.
- Creating interactive Plotly visualizations.
- Performing predictive analysis on delivery performance.
- Connecting the project to a SQL database.
- Developing a Streamlit dashboard for web-based interaction
## Author

**Odirile Lekalakala**
GitHub: https://github.com/odirile25
Aspiring Data Analyst | Software Engineering Graduate | Python & SQL Enthusiast