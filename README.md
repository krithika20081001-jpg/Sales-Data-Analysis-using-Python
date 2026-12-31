# Sales Data Analysis using Python

A beginner-friendly data analysis project that explores sample sales records, calculates revenue, finds top-performing products, compares regional performance, and visualizes monthly sales trends.

## Features
- Loads sales records from a CSV file using Pandas.
- Calculates revenue using Quantity × Unit Price.
- Displays total revenue, transactions, units sold, and average order value.
- Identifies the top five products by revenue.
- Summarizes sales by region and month.
- Generates monthly, product-wise, and regional charts using Matplotlib.
- Exports a product-wise sales summary to CSV.

## Technologies
- Python
- Pandas
- Matplotlib
- CSV

## Project structure
```text
Sales-Data-Analysis-using-Python/
├── data/
│   └── sales_data.csv
├── outputs/                 # Created automatically when the program runs
├── main.py
├── requirements.txt
└── README.md
```

## How to run
1. Install Python 3.
2. Open this folder in VS Code.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run:
   ```bash
   python main.py
   ```
5. Open the `outputs` folder to view the generated charts and CSV summary.

## Dataset columns
- Date: transaction date
- Product: product name
- Category: product category
- Region: sales region
- Quantity: number of units sold
- Unit_Price: price per unit in Indian rupees

**Note:** The included CSV contains sample learning data, not actual company sales records.

## Learning outcomes
Practice with CSV files, Pandas DataFrames, data cleaning, grouping, aggregation, sorting, basic statistics, and data visualization.
