# 🏦 Bank Transaction Analyzer

### Financial Trends • Customer Behaviour • Banking Operations • Transaction Anomalies

![Python](https://img.shields.io/badge/Python-Data%20Analytics-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Processing-150458?style=for-the-badge&logo=pandas)
![Streamlit](https://img.shields.io/badge/Streamlit-Interactive%20Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-Anomaly%20Detection-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)

## 📌 Project overview

Bank Transaction Analyzer is an end-to-end Python data analytics project that transforms synthetic banking transactions into meaningful financial, customer and operational insights. The workflow covers data cleaning, exploratory data analysis (EDA), statistical analysis, RFM customer segmentation, anomaly screening and an interactive Streamlit dashboard.

The dashboard automatically loads the existing final dataset from the project directory. No manual CSV upload is required.

## 🎯 Project objectives

- Improve data quality by correcting inconsistent dates, labels and numerical formats.
- Analyze transaction volumes, successful transaction values and monthly growth.
- Compare deposits, withdrawals, banking channels and city-level performance.
- Understand customer activity, repeat engagement and value concentration.
- Segment customers using Recency, Frequency and Monetary (RFM) analysis.
- Screen unusual transaction amounts using Isolation Forest.
- Present findings through statistical charts, interactive dashboards and downloadable reports.

## 📊 Dataset and key performance indicators

The project uses a **synthetic Indian banking dataset**, covering **1 January 2024 to 30 November 2026**. It does not contain real customer banking records.

| Metric | Value |
|---|---:|
| Raw records | 15,000 |
| Original columns | 10 |
| Exact duplicates in raw data | 300 |
| Missing cells in raw data | 983 |
| Cleaned / final records | 14,229 |
| Removed records | 771 |
| Data retention | 94.86% |
| Final analytical columns | 18 |
| Unique customers | 2,584 |
| Successful transactions | 12,556 |
| Failed transactions | 859 |
| Transaction success rate | 88.24% |
| Transaction failure rate | 6.04% |
| Successful transaction value | ₹5,93,95,763.68 (₹5.94 Cr) |
| Average successful transaction value | ₹4,730.47 |

*Source: supplied raw, cleaned and final CSV files. Values represent the full dataset before dashboard filters.*

### Dataset fields

| Field | Description |
|---|---|
| `transaction_id` | Transaction identifier |
| `customer_id` | Synthetic customer identifier |
| `transaction_date` | Transaction date |
| `transaction_type` | Deposit, withdrawal, transfer or payment |
| `amount_inr` | Transaction amount in INR |
| `account_type` | Account category |
| `transaction_channel` | Banking channel |
| `merchant_category` | Merchant or spending category |
| `transaction_status` | Success, failed, pending, reversed or unknown |
| `city` | Geographical category |

The final dataset adds `year`, `month`, `month_number`, `day`, `day_name`, `quarter`, `year_month` and `amount_category` for time-based and value-based analysis.

## 🛠️ Tools and technologies

| Technology | Usage |
|---|---|
| Python | End-to-end analytical workflow |
| Pandas | Data cleaning, aggregation, pivot tables and reports |
| NumPy | Statistical calculations and conditional classification |
| Seaborn | Statistical visualizations in notebooks |
| Matplotlib | Notebook chart creation and formatting |
| Scikit-learn | Isolation Forest anomaly detection |
| Plotly | Interactive dashboard charts |
| Streamlit | Web dashboard, filters and report downloads |
| VS Code / Jupyter Notebook | Development and analysis |

## 🔄 Analytical workflow

```mermaid
flowchart TD
    A[Raw CSV - 15,000 rows] --> B[Data inspection and quality checks]
    B --> C[Cleaning and validation - 14,229 rows]
    C --> D[Feature engineering - 18 columns]
    D --> E[Exploratory and statistical analysis]
    E --> F[Financial and operational analytics]
    E --> G[Customer analytics and RFM]
    E --> H[Isolation Forest anomaly screening]
    F --> I[Reports and Streamlit dashboard]
    G --> I
    H --> I
```

### Data cleaning

- Removed duplicate records and invalid essential fields.
- Standardized column names, text labels and date formats.
- Converted currency-formatted amounts to numerical values.
- Removed invalid amounts and known synthetic extreme errors; retained legitimate-looking high values.
- Used `Unknown` for missing categorical information rather than inventing values.
- Validated transaction identifiers and exported the cleaned dataset.

The supplied final CSV has zero missing cells and zero exact duplicate rows.

## 📈 Analysis and visualizations

| Analysis | Visualization / output |
|---|---|
| Transaction type and account mix | Bar charts |
| Transaction status distribution | Donut chart |
| Monthly volume and active customers | Line charts |
| Successful transaction value | Area chart |
| Deposits vs withdrawals | Grouped bar chart |
| Net deposit-withdrawal movement | Diverging bar chart |
| Daily values and moving averages | Time-series line chart |
| Channel and city performance | Horizontal and stacked bar charts |
| Transaction amount distribution | Histogram, box plot, violin plot and KDE |
| Customer behaviour | Scatter, regression and joint plots |
| Correlation analysis | Heatmap |
| RFM segmentation | Segment bar chart, donut, heatmap and scatter plot |
| Customer value concentration | Pareto curve |
| Repeat customer activity | Cohort retention heatmap |
| Unusual transaction amounts | Anomaly scatter plot and report |

Not all notebook visualizations appear in the web dashboard; the dashboard focuses on selected interactive analyses.

## 💻 Interactive dashboard

The Streamlit application provides a dark banking theme, KPI cards, interactive Plotly visualizations, top navigation, date and category filters, and downloadable CSV reports.

| Dashboard page | Content |
|---|---|
| Executive Overview | KPIs, transaction types, status mix, monthly volume and account types |
| Financial Trends | Monthly successful value, deposits vs withdrawals, amount distribution, merchant payment values and moving averages |
| Channel & City Performance | Channel usage, city rankings, status breakdown and city-level summary |
| Customer Analytics | RFM segmentation, customer frequency vs value, monthly activity and Pareto analysis |
| Anomaly Analysis | Isolation Forest screening, configurable assumed anomaly proportion and flagged transaction downloads |
| Data Explorer | Dataset preview and CSV export |

Filters: date range, city, transaction type, banking channel, account type and transaction status. KPI values and charts update according to the selected records.

### Executive Overview

![Executive Overview](images/Executive_Overview.png)

*Dashboard KPIs and transaction activity.*

### Financial Trends

![Financial Trends](images/Financial_Trends.png)

*Successful transaction values and cash movement.*

### Customer Analytics

![Customer Analytics](images/Customer_Analytics.png)

*Customer segments and engagement patterns.*

## 📉 Analytical chart gallery

### Monthly Transaction Trend

![Monthly Transaction Trend](images/Monthly_Transaction_Trend.png)

*Transaction volume over time.*

### RFM Customer Segmentation

![RFM Customer Segmentation](images/RFM_Customer_Segmentation.png)

*Customer groups based on recency, frequency and monetary value.*

### Customer Retention Heatmap

![Customer Retention Heatmap](images/Customer_Retention_Heatmap.png)

*Repeat observed customer activity by cohort.*

### Pareto Analysis

![Pareto Analysis](images/Pareto_Analysis.png)

*Concentration of successful transaction value across customers.*

### Transaction Anomaly Detection

![Transaction Anomaly Detection](images/Transaction_Anomaly_Detection.png)

*Unusual transaction amounts flagged for review, not confirmed fraud.*

## 🔍 Key findings

Calculated from the supplied final dataset and exported reports:

- **Payment** is the most common transaction type, with **5,650** records.
- **January 2026** has the highest observed monthly successful transaction value, approximately **₹21.26 lakh**.
- **Kochi** leads city-wise successful transaction value at approximately **₹64.71 lakh**.
- **Debit Card** has the highest observed failure rate among named channels, at **6.75%**.
- The top 20% of customers with successful activity (rounded down) contribute approximately **49.56%** of successful transaction value.
- The saved RFM report contains **2,572** customers with successful activity; **Low Activity** is the largest segment (654 customers), while **Champions** contribute 26.59% of successful value.
- The saved anomaly report flags **251** successful transactions as unusual. This is an exploratory result, not confirmed fraud.

RFM scores and anomaly counts in the interactive app can differ from saved notebook reports because the app recomputes them using current filters and its scoring/model implementation.

## 💡 Business recommendations

- Investigate the causes of higher failure rates in banking channels before prioritizing service improvements.
- Use customer segmentation to design and test targeted engagement campaigns.
- Monitor transaction volume and moving averages to support operational planning.
- Review unusual transaction amounts against appropriate source records rather than automatically treating them as fraudulent.
- Maintain consistent data validation and reporting standards.

These are proposed actions for the synthetic case study, not proven outcomes from a real bank.

## 📁 Project structure

```text
Bank_Transaction_Analyzer/
├── app.py
├── requirements.txt
├── README.md
├── Bank_Transaction_Analyser.ipynb
├── BTA_Project.ipynb
├── Bank_Transaction_Analyzer_Raw_Dataset.csv
├── Bank_Transaction_Analyzer_Cleaned_Dataset.csv
├── Bank_Transaction_Analyzer_Final_Dataset.csv
├── Channel_Performance_Report.csv
├── City_Performance_Report.csv
├── Customer_Behaviour_Analysis.csv
├── Customer_Retention_Report.csv
├── Customer_Segment_Summary.csv
├── Monthly_Growth_Report.csv
├── RFM_Customer_Analysis.csv
├── Transaction_Anomaly_Report.csv
├── Bank_Transaction_Analyzer_Final_Presentation.pptx
└── images/
    ├── Executive_Overview.png
    ├── Financial_Trends.png
    ├── Customer_Analytics.png
    ├── Monthly_Transaction_Trend.png
    ├── RFM_Customer_Segmentation.png
    ├── Customer_Retention_Heatmap.png
    ├── Pareto_Analysis.png
    └── Transaction_Anomaly_Detection.png
```

## 🚀 Installation and execution

### 1. Open the project folder

Download or clone the project repository and open its folder in VS Code. Keep `app.py`, `requirements.txt` and `Bank_Transaction_Analyzer_Final_Dataset.csv` in the same directory.

### 2. Install dashboard dependencies

Open the VS Code terminal in the project folder and run:

```bash
python -m pip install -r requirements.txt
```

For the original notebooks, install the additional visualization and notebook dependencies if needed:

```bash
python -m pip install seaborn matplotlib jupyter jinja2
```

### 3. Launch the dashboard

```bash
python -m streamlit run app.py
```

Open **http://localhost:8501** in your browser if it does not open automatically. The dashboard uses the final dataset first and the cleaned dataset as a fallback; no upload is needed. Keep the raw CSV for notebook analysis rather than dashboard use.

To stop the local server, press `Ctrl+C` in the terminal.

## 📦 Project deliverables

- Python notebooks for cleaning, exploratory analysis and advanced analytics.
- Raw, cleaned and final CSV datasets.
- Eight exported analytical reports covering customers, channels, cities, growth, retention and anomalies.
- Interactive Streamlit dashboard and dependency file.
- A ten-slide PowerPoint presentation.

## ⚠️ Limitations

- The dataset is synthetic; the findings cannot be generalized to real banking customers.
- Transaction value is money movement, not bank revenue, profit or account balance.
- RFM measures observed activity and value, not verified customer lifetime value.
- Cohort retention measures repeat observed transactions, not confirmed account retention.
- Isolation Forest uses transaction amounts and an assumed anomaly proportion; there are no verified fraud labels.
- Dashboard metrics change with filters; saved report statistics describe the original analysis selection.

## ✅ Conclusion

This project demonstrates a complete data analyst workflow: transforming raw data into reliable analytical datasets, identifying patterns through statistical techniques, communicating findings through charts and reports, and delivering a usable interactive dashboard. It showcases Python, data quality management, business analytics, customer segmentation and data storytelling in a banking case study.

---

**Domain:** Banking & Financial Analytics  
**Project type:** Data Analytics Portfolio  
**Data source:** Synthetic educational dataset
