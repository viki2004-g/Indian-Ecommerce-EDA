# Indian E-Commerce Transactions | EDA Capstone

## Project Overview

An end-to-end Exploratory Data Analysis project developed
as part of the C-DAC Big Data Analytics program.

The project analyzes 2 million Indian e-commerce transactions
from 2022 to 2024 to identify business trends, customer
behaviour, operational challenges and growth opportunities.

## Key Business KPIs

| Metric | Value |
|---|---:|
| Original Records | 2,030,000 |
| Cleaned Records | 2,000,000 |
| Total Features | 30 |
| Unique Customers | 481,901 |
| Gross Transaction Value | Rs. 1,230.49 Crore |
| Average Transaction Value | Rs. 6,152.43 |
| Overall Return Rate | 15.03% |
| Average Delivery Duration | 9 Days |
| Repeat Customer Rate | 92.98% |
| Business Questions Covered | 44 |

## Technology Stack

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- SciPy
- Google Colab
- Jupyter Notebook
- Git and GitHub

## Project Workflow

Raw Dataset
-> Data Quality Assessment
-> Data Cleaning
-> Data Validation
-> Exploratory Data Analysis
-> Business Insights
-> Financial Impact Estimation
-> Business Recommendations

## Business Analysis Modules

| Module | Questions |
|---|---:|
| Return Analysis | 5 |
| Delivery Performance | 5 |
| Payment Mode Analysis | 6 |
| Regional Performance | 6 |
| Category Performance | 6 |
| Customer Segmentation and LTV | 6 |
| Time Series and Seasonality | 5 |
| Outliers and Data Anomalies | 5 |
| Total | 44 |

## Key Findings

- Removed 30,000 exact duplicate records.
- Retained approximately 98.52% of original records.
- Electronics recorded the highest return rate of 15.15%.
- Sports recorded the lowest return rate of 14.93%.
- Average valid delivery duration was approximately 9 days.
- COD accounted for approximately 16.71% of transactions.
- Maharashtra and Delhi contributed 27.04% of gross value.
- Negative shipping costs were identified and corrected.

## Business Recommendations and Financial Impact

| Recommendation | Potential Annual Impact |
|---|---|
| Convert 20% of COD transactions to UPI | Rs. 11.14-22.27 Lakh gross savings |
| Reduce returns by one percentage point | Rs. 4.10 Crore gross value associated with avoided returns |
| Generate an extra transaction from 1% of customers | Rs. 2.96 Crore additional gross value |

These are illustrative scenarios based on documented
assumptions, not guaranteed profits or realized savings.

## Project Structure

    Indian-Ecommerce-EDA/
    |
    |-- data/
    |   |-- README.md
    |
    |-- notebooks/
    |   |-- capstone-eda.ipynb
    |
    |-- scripts/
    |   |-- data_cleaning.py
    |
    |-- reports/
    |   |-- Data_Cleaning_Report.pdf
    |   |-- EDA_Report.pdf
    |   |-- Executive_Summary.pdf
    |
    |-- visualizations/
    |
    |-- requirements.txt
    |-- .gitignore
    |-- README.md

## Project Reports

- [Data Cleaning Report](reports/Data_Cleaning_Report.pdf)
- [Exploratory Data Analysis Report](reports/EDA_Report.pdf)
- [Executive Summary](reports/Executive_Summary.pdf)

## Visualizations

Explore the exported charts in the
[Visualizations Folder](visualizations/).

## How to Run the Project

1. Clone the repository.
2. Install the required Python libraries:

       pip install -r requirements.txt

3. Place the raw dataset inside the data directory.
4. Run the data cleaning script:

       python scripts/data_cleaning.py --input data/ecommerce-transactions-raw.csv --output data/ecommerce-transactions-cleaned.csv

5. Open notebooks/capstone-eda.ipynb.
6. Configure dataset paths for your environment.
7. Execute the notebook cells sequentially.

## Dataset Limitations

- Large CSV files are excluded from the repository.
- Actual product acquisition costs are unavailable.
- Promised delivery dates are unavailable.
- Valid shipping costs contain only zero values.
- Negative GST values require further investigation.
- Gross transaction value includes assumed GST and is
  calculated before refunds and cancellation adjustments.
- Historical customer spending is not predictive CLV.
- Financial impact estimates depend on scenario assumptions.

## Skills Demonstrated

- Large-scale data processing
- Data cleaning and preprocessing
- Exploratory data analysis
- Statistical analysis
- Data visualization
- Customer segmentation
- Business intelligence
- Financial impact estimation
- Technical documentation

## Conclusion

This project demonstrates how large-scale transactional
data can be transformed into actionable business insights
through Python-based data analytics.

Developed as part of the C-DAC Big Data Analytics program.
