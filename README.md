# E-commerce Sales and Customer Analysis
# Commerce IQ – E-commerce Sales & Customer Analytics

\<p align="center">   \<strong>Turning E-commerce Data into Business Insights\</strong> \</p>

\<p align="center">   \<img src="[https://img.shields.io/badge/Python-Data%20Analysis-blue?logo=python](https://img.shields.io/badge/Python-Data%20Analysis-blue?logo=python)" />   \<img src="[https://img.shields.io/badge/Pandas-Data%20Cleaning-150458?logo=pandas](https://img.shields.io/badge/Pandas-Data%20Cleaning-150458?logo=pandas)" />   \<img src="[https://img.shields.io/badge/Streamlit-Web%20App-FF4B4B?logo=streamlit](https://img.shields.io/badge/Streamlit-Web%20App-FF4B4B?logo=streamlit)" />   \<img src="[https://img.shields.io/badge/Plotly-Visualization-3F4F75?logo=plotly](https://img.shields.io/badge/Plotly-Visualization-3F4F75?logo=plotly)" />   \<img src="[https://img.shields.io/badge/Status-Completed-success](https://img.shields.io/badge/Status-Completed-success)" /> \</p>

\<p align="center">
&#x20; \<a href="[https://commerceiq-ecommerce-analytics-tzbosbmw3dxgodtelfsfft.streamlit.app/](https://commerceiq-ecommerce-analytics-tzbosbmw3dxgodtelfsfft.streamlit.app/)">
&#x20;   🚀 VIEW LIVE DASHBOARD
&#x20; \</a>
\</p>


An end-to-end data analytics project that explores e-commerce order data to understand sales performance, product and category contribution, customer purchasing behaviour, payment preferences, order fulfilment, and shipping performance.

The project combines **Python-based data cleaning and exploratory data analysis**, an **Excel analysis report**, and an **interactive Streamlit dashboard** built with Plotly.

<p align="center">
  <a href="https://commerceiq-ecommerce-analytics-tzbosbmw3dxgodtelfsfft.streamlit.app/">
    <strong>🚀 Open the Live Commerce IQ Dashboard</strong>
  </a>
</p>

![Commerce IQ Streamlit dashboard](images/Ecommerce_Streamlit_Dashboard.png)

---

## Table of Contents

- [Project Overview](#project-overview)
- [Project Objectives](#project-objectives)
- [Dataset Overview](#dataset-overview)
- [Data Dictionary](#data-dictionary)
- [Tools and Technologies](#tools-and-technologies)
- [Project Workflow](#project-workflow)
- [Data Cleaning](#data-cleaning)
- [Analysis and KPIs](#analysis-and-kpis)
- [Key Findings](#key-findings)
- [Data Visualizations](#data-visualizations)
- [Interactive Streamlit Dashboard](#interactive-streamlit-dashboard)
- [Excel Analysis Report](#excel-analysis-report)
- [Project Structure](#project-structure)
- [Installation and Setup](#installation-and-setup)
- [How to Run the Project](#how-to-run-the-project)
- [Future Enhancements](#future-enhancements)

---

## Project Overview

The **E-commerce Sales and Customer Analysis** project analyzes 10,000 order records covering the period from **1 January 2023 to 31 December 2025**.

The analysis focuses on the commercial questions that an e-commerce business may need to answer:

- Which product categories and products generate the most revenue?
- How does revenue change over time?
- Which cities contribute the most sales?
- Who are the highest-spending customers?
- Which payment methods are most frequently used?
- What proportion of orders are delivered, shipped, cancelled, or returned?
- How do profit and sales compare across product categories?
- How long does shipping take across different cities?

The results are presented through charts, summary tables, an Excel report, and a filterable Streamlit application.

## Project Objectives

1. Clean and prepare the raw order dataset for analysis.
2. Explore sales, profit, quantity, discount, and shipping information.
3. Identify high-performing products and product categories.
4. Study customer spending patterns and customer segments.
5. Understand payment method preferences and order status distribution.
6. Compare city-wise sales and shipping performance.
7. Build clear visualizations to communicate business findings.
8. Develop an interactive dashboard that allows users to filter and explore the data.

## Dataset Overview

The uploaded project dataset contains the following:

| Dataset detail | Value |
|---|---:|
| Total order records | 10,000 |
| Total columns | 18 |
| Unique order IDs | 10,000 |
| Unique customers | 2,451 |
| Cities represented | 12 |
| Product categories | 5 |
| Product names | 25 |
| Date coverage | Jan 2023 – Dec 2025 |
| Customer age range | 18–65 years |

### Product categories

- Electronics
- Home & Kitchen
- Fashion
- Beauty
- Books

### Cities represented

Ahmedabad, Bengaluru, Chennai, Coimbatore, Delhi, Hyderabad, Jaipur, Kochi, Kolkata, Madurai, Mumbai, and Pune.

### Order statuses

- Delivered
- Shipped
- Cancelled
- Returned

### Payment methods

- UPI
- Credit Card
- Debit Card
- Cash on Delivery
- Net Banking

> **Data note:** The uploaded raw CSV was checked during this project. It contained 10,000 rows, 18 columns, no missing values, and no exact duplicate rows at the time of inspection. The cleaning notebook still performs missing-value and duplicate checks before exporting the cleaned file.

## Data Dictionary

| Column | Description |
|---|---|
| `Order_ID` | Unique identifier for each order |
| `Order_Date` | Date on which the order was placed |
| `Customer_ID` | Identifier for the customer who placed the order |
| `Customer_Age` | Customer age in years |
| `Gender` | Customer gender category |
| `City` | Customer city |
| `Product_Category` | Product category |
| `Product_Name` | Name of the purchased product |
| `Quantity` | Number of units in the order |
| `Unit_Price_INR` | Price per unit in Indian rupees |
| `Discount_Percent` | Discount percentage applied |
| `Discount_Amount_INR` | Discount amount in Indian rupees |
| `Sales_Amount_INR` | Order sales amount in Indian rupees |
| `Cost_Amount_INR` | Cost amount in Indian rupees |
| `Profit_INR` | Profit amount in Indian rupees |
| `Payment_Method` | Payment method selected for the order |
| `Order_Status` | Current order status |
| `Shipping_Days` | Number of days taken for shipping |

## Tools and Technologies

| Tool / library | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data loading, cleaning, transformation, and aggregation |
| NumPy | Numerical operations and customer segmentation |
| Matplotlib | Static charts and plots |
| Seaborn | Statistical visualizations |
| Plotly | Interactive dashboard charts |
| Streamlit | Interactive web application |
| OpenPyXL | Excel file reading and writing |
| Jupyter Notebook / VS Code | Development and analysis environment |
| Microsoft Excel | Reviewing cleaned data and analysis summaries |
| GitHub | Project version control and portfolio hosting |

## Project Workflow

```text
Raw CSV Dataset
      |
      v
Data Loading and Inspection
      |
      v
Data Cleaning and Date Conversion
      |
      v
Cleaned Excel Dataset
      |
      v
Exploratory Data Analysis (EDA)
      |
      v
Business Metrics and Customer Analysis
      |
      +-----------------------+
      |                       |
      v                       v
Static Charts             Excel Report
      |
      v
Interactive Streamlit Dashboard
      |
      v
Business Findings and Recommendations
```

## Data Cleaning

The cleaning workflow is documented in `Sales_Analysis_Cleaning.ipynb`.

### Steps performed

1. Imported the raw CSV file using Pandas.
2. Checked the first and last records using `head()` and `tail()`.
3. Inspected the dataset dimensions using `shape`.
4. Reviewed column names and data types using `columns` and `info()`.
5. Generated descriptive statistics using `describe()`.
6. Checked missing values using `isnull().sum()`.
7. Checked duplicate rows using `duplicated().sum()`.
8. Removed duplicate rows using `drop_duplicates()`.
9. Converted `Order_Date` into a datetime column.
10. Exported the cleaned dataset to Excel.

### Main cleaning code

```python
import pandas as pd

# Load the raw dataset
df = pd.read_csv("Ecommerce_Sales_Customer_Analysis_10000_Rows.csv")

# Inspect the dataset
print(df.shape)
print(df.info())
print(df.isnull().sum())
print("Duplicate rows:", df.duplicated().sum())

# Remove duplicate records
df = df.drop_duplicates().copy()

# Convert the order date
df["Order_Date"] = pd.to_datetime(
    df["Order_Date"],
    format="%d-%m-%Y",
    errors="coerce"
)

# Save the cleaned dataset
df.to_excel("Ecommerce_Cleaned_Dataset.xlsx", index=False)

print("Cleaned dataset saved successfully.")
```

The uploaded cleaned Excel file contains **10,000 rows and 18 columns**.

## Analysis and KPIs

Sales and profit KPIs in the analysis and dashboard are calculated using **Delivered orders**. Order-status and payment-method distributions use the full filtered order set.

### Main KPIs

| KPI | Calculation |
|---|---|
| Total Revenue | Sum of `Sales_Amount_INR` for delivered orders |
| Net Profit | Sum of `Profit_INR` for delivered orders |
| Total Orders | Distinct order IDs across the selected order records |
| Unique Customers | Distinct customer IDs across the selected records |
| Units Sold | Sum of `Quantity` for delivered orders |
| Average Order Value (AOV) | Delivered revenue ÷ delivered order count |
| Profit Margin | Delivered profit ÷ delivered revenue × 100 |
| Delivery Rate | Delivered order count ÷ all order count × 100 |
| Return Rate | Returned order count ÷ all order count × 100 |
| Cancellation Rate | Cancelled order count ÷ all order count × 100 |
| Average Shipping Days | Mean shipping days for delivered orders |

### Overall results from the uploaded dataset

These figures are calculated from the uploaded cleaned dataset before applying dashboard filters.

| Metric | Result |
|---|---:|
| Total orders | 10,000 |
| Delivered orders | 7,819 |
| Unique customers | 2,451 |
| Delivered revenue | ₹70,721,149.57 |
| Delivered profit | ₹21,211,992.64 |
| Units sold in delivered orders | 23,530 |
| Average order value | ₹9,044.78 |
| Profit margin | 29.99% |
| Delivery rate | 78.19% |
| Return rate | 5.44% |
| Cancellation rate | 6.87% |
| Average shipping time for delivered orders | 4.49 days |

**Metric interpretation:** Revenue and profit above exclude shipped, cancelled, and returned orders, matching the delivered-order calculation used in the analysis and Streamlit application.

## Key Findings

The following findings are calculated from the uploaded dataset:

1. **Electronics is the leading category**, with delivered sales of ₹34,662,873.23.
2. **Home & Kitchen** is the second-highest category, with delivered sales of ₹17,242,338.10.
3. **Jaipur** is the highest-revenue city, with delivered sales of ₹6,232,806.29.
4. **March 2024** is the peak month in delivered revenue, at ₹2,275,047.01.
5. **Keyboard** is the top product by delivered revenue, at ₹7,370,370.55.
6. **UPI** is the most frequently used payment method, representing 33.39% of orders.
7. **Delivered orders account for 78.19%** of all orders.
8. The delivered-order profit margin is approximately **29.99%**.

These are descriptive findings from this dataset; they should not be interpreted as proof that one factor caused another.

## Data Visualizations

The following seven chart images are included in the project.

### 1. Category-wise Sales Analysis

Shows delivered revenue by product category and highlights the categories contributing the most sales.

![Category-wise Sales Analysis](charts/Category_Sales.png)

### 2. Monthly Revenue Trend

Shows how delivered revenue changes month by month over the dataset period.

![Monthly Revenue Trend](charts/Monthly_Revenue.png)

### 3. Top 10 Products by Revenue

Compares the ten products with the highest delivered revenue.

![Top 10 Products](charts/Top_10_Products.png)

### 4. Payment Method Distribution

Shows the share of orders by payment method.

![Payment Method Distribution](charts/Payment_Methods.png)

### 5. Order Status Distribution

Compares delivered, shipped, cancelled, and returned orders.

![Order Status Distribution](charts/Order_Status.png)

### 6. Category-wise Sales vs Profit

Compares delivered sales and profit across product categories.

![Sales vs Profit](charts/Sales_vs_Profit.png)

### 7. Top 10 Customers by Spending

Highlights the ten customers with the highest delivered-order spending.

![Top 10 Customers](charts/Top_10_Customers.png)

### Additional exploratory analysis in the notebook

The notebook also includes code for further exploratory visualizations, including:

- Customer age histogram
- Sales and profit scatter plot
- Category-wise sales box plot
- Numerical correlation heatmap
- Cumulative revenue area plot
- City-wise product-category stacked bar chart
- Order distribution by gender
- Shipping-days violin plot
- Sales amount density plot
- Pair plot of selected numerical variables
- Product performance bubble chart
- Discount percentage vs profit regression plot
- Category-wise discount strip plot
- Shipping performance swarm plot
- Yearly revenue step plot
- Customer spending ECDF plot
- Customer segmentation chart
- City-wise average shipping-days chart

## Interactive Streamlit Dashboard

The project includes an interactive web application named **Commerce IQ**.

**Live dashboard:**  
[Open Commerce IQ – E-commerce Analytics](https://commerceiq-ecommerce-analytics-tzbosbmw3dxgodtelfsfft.streamlit.app/)

![Commerce IQ interactive dashboard screenshot](images/Ecommerce_Streamlit_Dashboard.png)

### Dashboard pages

| Page | Main contents |
|---|---|
| Executive overview | KPI cards, revenue over time, order fulfilment, revenue by category, top cities, and business insights |
| Sales performance | Monthly revenue, category-wise sales, top products, city-wise revenue, sales vs profit, and sales-profit relationship |
| Customer insights | Customer age distribution, orders by gender, top customers, and customer segments |
| Order & shipping | Return rate, cancellation rate, average shipping days, payment distribution, order status, and shipping days by city |
| Dataset explorer | Filtered data table and filtered CSV download |

### Interactive filters and features

- Order date range filter
- City filter
- Product category filter
- Gender filter
- Payment method filter
- Optional CSV or Excel upload
- Interactive Plotly charts
- Filtered dataset preview
- Download filtered records as CSV

The application calculates sales and profit using delivered orders. The order and payment distributions are based on the filtered records across order statuses.

## Excel Analysis Report

`Ecommerce_Final_Analysis_Report.xlsx` contains six worksheets:

| Worksheet | Contents |
|---|---|
| Cleaned Data | Cleaned order-level data with additional date and age-group fields |
| Category Analysis | Category-wise sales, profit, and quantity |
| City Analysis | City-wise sales, profit, and quantity |
| Product Analysis | Product-wise sales, profit, and quantity |
| Customer Segmentation | Customer-level delivered sales and customer segment |
| Shipping Analysis | Average shipping days by city |

Customer segments in the report are based on delivered sales:

- **High Value:** ₹50,000 and above
- **Medium Value:** ₹20,000 to below ₹50,000
- **Low Value:** Below ₹20,000

## Project Structure

Arrange the GitHub repository like this. Keep the image names and folder paths consistent with the Markdown image links above.

```text
Ecommerce-Sales-Customer-Analysis/
│
├── app.py
├── README.md
├── requirements.txt
│
├── Ecommerce_Sales_Customer_Analysis_10000_Rows.csv
├── Ecommerce_Cleaned_Dataset.xlsx
├── Ecommerce_Final_Analysis_Report.xlsx
│
├── Sales_Analysis_Cleaning.ipynb
│
├── charts/
│   ├── Category_Sales.webp
│   ├── Monthly_Revenue.webp
│   ├── Top_10_Products.webp
│   ├── Payment_Methods.webp
│   ├── Order_Status.webp
│   ├── Sales_vs_Profit.webp
│   └── Top_10_Customers.webp
│
└── images/
    └── Ecommerce_Streamlit_Dashboard.webp
```

> The uploaded image previews are WebP files. If you upload PNG versions instead, change `.webp` to `.png` in the corresponding README image paths.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/Ecommerce-Sales-Customer-Analysis.git
```

### 2. Open the project folder

```bash
cd Ecommerce-Sales-Customer-Analysis
```

### 3. Create a virtual environment (recommended)

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install dashboard dependencies

```bash
pip install -r requirements.txt
```

The supplied `requirements.txt` contains the application dependencies:

- Streamlit
- Pandas
- Plotly
- OpenPyXL

### 5. Install notebook analysis dependencies

To run the Jupyter notebook and reproduce the static charts, install:

```bash
pip install numpy matplotlib seaborn jupyter
```

## How to Run the Project

### Run the Streamlit application

Make sure `app.py` and `Ecommerce_Cleaned_Dataset.xlsx` are in the project root. The application checks for `Ecommerce_Cleaned_Dataset.xlsx` beside `app.py` by default. You can also upload a CSV or XLSX file through the dashboard sidebar.

Run:

```bash
streamlit run app.py
```

Streamlit will display a local URL, usually:

```text
http://localhost:8501
```

### Run the data analysis notebook

1. Open the project folder in VS Code.
2. Open `Sales_Analysis_Cleaning.ipynb`.
3. Select your installed Python environment as the notebook kernel.
4. Make sure the raw CSV is in the project folder.
5. If you rename the raw CSV to `Ecommerce_Sales_Customer_Analysis_10000_Rows.csv`, update the first `pd.read_csv()` path in the notebook to match.
6. Run the notebook cells in order.

## Future Enhancements

- Add repeat-purchase and customer-retention analysis.
- Add cohort analysis to study customer activity over time.
- Add RFM-based customer segmentation.
- Add product return and cancellation reason analysis if those fields become available.
- Add sales forecasting using historical data.
- Add automated report exports from the Streamlit dashboard.
- Add more detailed delivery-time and discount effectiveness analysis.

---

## Author

**E-commerce Sales and Customer Analysis**  
A data analytics portfolio project built using Python, Pandas, NumPy, Matplotlib, Seaborn, Streamlit, Plotly, and Excel.

**Project focus:** Data cleaning · Exploratory data analysis · Business analytics · Data visualization · Interactive dashboard development

---

*This README describes the files and results supplied with this project. Update the repository URL, author details, and image paths if your GitHub repository uses different names.*
