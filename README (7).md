# Commerce IQ | E-commerce Sales & Customer Analytics

An interactive business intelligence dashboard built with Python and Streamlit to explore e-commerce sales, profitability, customer behavior, and order fulfillment.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas&logoColor=white) ![Plotly](https://img.shields.io/badge/Plotly-3F4F75?logo=plotly&logoColor=white)

## Project Overview

This portfolio project transforms 10,000 e-commerce order records into an interactive, multi-page analytics website. It combines data cleaning, exploratory data analysis, business metrics, and interactive visualization to support data-driven business decisions.

## Business Objectives

- Evaluate revenue, profit, and sales performance across products and cities.
- Identify high-value customers and understand customer demographics.
- Monitor order fulfillment, returns, cancellations, and shipping performance.
- Enable users to explore and export filtered data without writing code.

## Dataset

The supplied CSV contains **10,000 records and 18 columns**, covering order details, customer information, products, pricing, discounts, costs, profit, payment methods, order status, and shipping days. Monetary values are in INR. The original dataset's external provenance has not been established.

| Field group | Columns |
|---|---|
| Orders | Order_ID, Order_Date, Order_Status |
| Customers | Customer_ID, Customer_Age, Gender, City |
| Products | Product_Category, Product_Name, Quantity |
| Financials | Unit_Price_INR, Discount_Percent, Discount_Amount_INR, Sales_Amount_INR, Cost_Amount_INR, Profit_INR |
| Operations | Payment_Method, Shipping_Days |

## Dashboard Pages

| Page | Features |
|---|---|
| Executive Overview | Eight KPI cards, revenue trend, order fulfillment, category and city performance, automatic business insights |
| Sales Performance | Monthly revenue, category sales, top 10 products, city revenue, sales vs. profit comparison and scatter plot |
| Customer Insights | Age distribution, orders by gender, top 10 customers and spending-based segmentation |
| Order & Shipping | Return rate, cancellation rate, average shipping days, payment methods and order status distribution |
| Dataset Explorer | Filtered data table and CSV export |

## Key Findings

Baseline results calculated from the supplied CSV before applying interactive filters:

| Metric | Value |
|---|---:|
| Total order records | 10,000 |
| Delivered orders | 7,819 |
| Delivered revenue | ₹7,07,21,149.57 |
| Delivered profit | ₹2,12,11,992.64 |
| Profit margin | 29.99% (approximately 30%) |
| Delivery rate | 78.19% |
| Shipped orders | 950 |
| Cancelled orders | 687 |
| Returned orders | 544 |

Revenue, profit, units sold and average order value use delivered orders only. Delivery, return and cancellation rates use all matching unique order IDs as the denominator. Customer segmentation uses delivered spending: high value ≥ ₹50,000, medium value ≥ ₹20,000 and below ₹50,000, and low value below ₹20,000. These are descriptive segments, not predictions.

## Data Cleaning and Analysis Workflow

1. Import the CSV or Excel dataset using Pandas.
2. Remove duplicate rows, parse order dates, trim categorical text and convert selected numerical columns.
3. Exclude records with invalid order dates and validate required columns.
4. Filter orders by date, city, product category, gender and payment method.
5. Aggregate data and calculate business KPIs.
6. Visualize results with Plotly and display them through Streamlit.

## Technologies Used

- **Python** — application development and analysis
- **Pandas** — data cleaning, filtering and aggregation
- **Plotly** — interactive charts and visualizations
- **Streamlit** — web application framework
- **OpenPyXL** — Excel file support
- **HTML and CSS** — custom dashboard styling
- **Jupyter Notebook** — original analysis workflow

## Project Structure

```text
CommerceIQ/
├── app.py
├── requirements.txt
├── README.md
├── Ecommerce_Sales_Customer_Analysis_10000_Rows (2)(1).csv
├── .streamlit/
│   └── config.toml
└── Sales_Analysis_Cleaning.ipynb  # Original notebook; add separately
```

## Installation and Usage

1. Download or clone this repository and open the project folder in VS Code.
2. Open a terminal in the project folder and install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Start the application:

   ```bash
   python -m streamlit run app.py
   ```

4. Open `http://localhost:8501` in your browser.
5. Navigate using the sidebar. The included CSV loads automatically; you can also upload a compatible CSV or Excel file.

## Deployment

To publish the dashboard with Streamlit Community Cloud:

1. Create a GitHub repository and upload the project files, including the dataset and `.streamlit/config.toml`.
2. Visit [Streamlit Community Cloud](https://share.streamlit.io/) and connect your GitHub account.
3. Create an app using the repository, branch and `app.py` as the entry point.
4. Deploy and copy the generated public website URL into your GitHub repository's About section.

Only publish datasets you have permission to share. Remove any confidential or personally identifiable information before publishing.

## Future Enhancements

- Add year-over-year and month-over-month growth comparisons.
- Introduce RFM customer segmentation and repeat-purchase analysis.
- Add inventory and product performance recommendations.
- Extend dashboard functionality with automated reporting.

## Conclusion

Commerce IQ demonstrates end-to-end data analytics skills, from data preparation and business KPI development to interactive visualization and web application development. It provides a consolidated view of e-commerce performance and supports exploration of sales, customers, and operations.
