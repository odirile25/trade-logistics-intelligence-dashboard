# Trade Logistics Intelligence Dashboard

## Project Overview

The Trade Logistics Intelligence Dashboard is an end-to-end data analytics project that explores a logistics shipment dataset to identify operational trends, customer patterns, shipment volumes, and delivery performance.

The project demonstrates a practical data workflow from raw data extraction and transformation to PostgreSQL analysis and Power BI visualization.

The goal is to transform raw logistics data into meaningful business insights that can support logistics and supply chain decision-making.
---

## Objectives

- Extract and explore a raw logistics dataset.
- Clean and transform shipment data using Python and Pandas.
- Standardize categorical values for analysis.
- Load transformed data into PostgreSQL.
- Perform SQL analysis to identify operational trends and patterns.
- Build an interactive Power BI dashboard.
- Communicate business insights through data visualizations.
- Demonstrate practical skills across the data analytics workflow.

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

## Data Transformation

The raw dataset was cleaned and transformed using Python and Pandas.

Key transformations included:

Removing duplicate records.
Standardizing shipment type values.
Translating shipment type categories from Turkish to English:
Kara → Road
Deniz → Sea
Hava → Air
Translating customer segment values into English.
Converting delivery status values:
1 → On Time
0 → Late
Preparing the dataset for loading into PostgreSQL.
---


## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- SQL
- PostgreSQL
- SQLAlchemy
- psycopg2
- python-dotenv
- Jupyter Notebook
- Microsoft Power BI
- Git & GitHub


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
|    ├──create_database.sql
|    └── Analysis.sql
├── reports/
|   ├──trade_logistics_intelligence_dashboard.pbix
├── images/
│
├── README.md
└── requirements.txt
```
## ETL Pipeline
The project follows a simple ETL workflow:

Raw Kaggle CSV
      │
      ▼
   Extract
      │
      ▼
Python / Pandas
      │
      ▼
 Transform & Clean
      │
      ▼
 PostgreSQL
      │
      ▼
 SQL Analysis
      │
      ▼
 Power BI Dashboard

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
SQL was used to investigate key business questions, including:

- Which customer segment generates the most shipments?
- What percentage of shipments are delivered on time?
- Does transport method affect delivery performance?
- Which cities generate the highest shipment volumes?
- Which cities receive the highest shipment volumes?
- Does shipment weight differ between on-time and late shipments?

The SQL analysis is located in the sql/ directory.



## Key Findings
- 1,000 shipments were analyzed.
- Individual customers generated the majority of shipments, with 696 shipments, compared with 304 corporate shipments.
- 840 shipments were delivered on time, while 160 were late, resulting in an overall on-time delivery rate of approximately 84%.
- Road transport was the most frequently used method, with 607 shipments, followed by Air with 308 and Sea with 85.
- Sea had the highest on-time delivery rate at approximately 84.71%, followed closely by Road at 84.68% and Air at 82.47%.
- Istanbul was the largest origin city by shipment volume, with 118 shipments.
- Ankara was the largest destination city by shipment volume, with 115 shipments.
- The average shipment weight was approximately 1,037 kg.
- The average shipment distance was approximately 995 km.
- Average shipment weight was relatively similar between on-time and late shipments, suggesting that shipment weight alone does not show a strong relationship with delivery performance in this dataset.
---



## How to Run the Project
1. Clone the repository
git clone https://github.com/odirile25/trade-logistics-intelligence-dashboard.git
2. Navigate to the project directory
cd trade-logistics-intelligence-dashboard
3. Create and activate a virtual environment
python -m venv .venv

Windows:

.venv\Scripts\activate
4. Install dependencies
pip install -r requirements.txt
5. Configure environment variables

Create a .env file in the project root containing your PostgreSQL connection details.

DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5433
DB_NAME=trade_logistics_db

Note: The .env file should not be committed to GitHub. Add it to .gitignore to protect database credentials.

6. Run the ETL pipeline
python scripts/etl_pipeline.py
7. Open the Power BI dashboard

Open:

reports/trade_logistics_intelligence_dashboard.pbix

## Future Improvements

Possible enhancements for future versions include:

- Adding interactive Power BI filters and slicers.
- Building more advanced logistics KPIs.
- Performing predictive analysis on delivery performance.
- Developing a Streamlit dashboard for web-based interaction.
- Adding automated data ingestion from an external data source.
- Expanding the SQL analysis with more advanced queries.
- Implementing automated ETL scheduling.
## Author

**Odirile Lekalakala**
GitHub: https://github.com/odirile25
Aspiring Data Analyst | Software Engineering Graduate | Python & SQL Enthusiast