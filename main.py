from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "sales_data.csv"
OUTPUT_DIR = BASE_DIR / "outputs"


def load_sales_data():
    """Load the CSV file and prepare it for analysis."""
    df = pd.read_csv(DATA_FILE)
    required_columns = {"Date", "Product", "Category", "Region", "Quantity", "Unit_Price"}
    missing = required_columns - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {', '.join(sorted(missing))}")

    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
    df["Unit_Price"] = pd.to_numeric(df["Unit_Price"], errors="coerce")
    df = df.dropna(subset=list(required_columns))
    df = df[(df["Quantity"] >= 0) & (df["Unit_Price"] >= 0)].copy()
    df["Sales"] = df["Quantity"] * df["Unit_Price"]
    df["Month"] = df["Date"].dt.to_period("M").astype(str)
    return df


def display_summary(df):
    total_sales = df["Sales"].sum()
    total_orders = len(df)
    total_units = df["Quantity"].sum()
    average_order_value = total_sales / total_orders if total_orders else 0

    print("\n========== SALES SUMMARY ==========")
    print(f"Total revenue       : Rs. {total_sales:,.2f}")
    print(f"Total transactions  : {total_orders}")
    print(f"Units sold          : {total_units:,.0f}")
    print(f"Average order value : Rs. {average_order_value:,.2f}")

    print("\nTop 5 products by revenue:")
    print(df.groupby("Product")["Sales"].sum().sort_values(ascending=False).head(5).to_string())

    print("\nSales by region:")
    print(df.groupby("Region")["Sales"].sum().sort_values(ascending=False).to_string())

    print("\nMonthly sales:")
    print(df.groupby("Month")["Sales"].sum().sort_index().to_string())


def create_charts(df):
    OUTPUT_DIR.mkdir(exist_ok=True)

    monthly_sales = df.groupby("Month")["Sales"].sum().sort_index()
    plt.figure(figsize=(9, 5))
    monthly_sales.plot(marker="o")
    plt.title("Monthly Sales Revenue")
    plt.xlabel("Month")
    plt.ylabel("Revenue (Rs.)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "monthly_sales.png", dpi=150)
    plt.close()

    top_products = df.groupby("Product")["Sales"].sum().sort_values(ascending=False).head(5)
    plt.figure(figsize=(9, 5))
    top_products.sort_values().plot(kind="barh")
    plt.title("Top 5 Products by Revenue")
    plt.xlabel("Revenue (Rs.)")
    plt.ylabel("Product")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "top_products.png", dpi=150)
    plt.close()

    region_sales = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
    plt.figure(figsize=(7, 7))
    region_sales.plot(kind="pie", autopct="%1.1f%%", startangle=90)
    plt.title("Sales Share by Region")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "regional_sales.png", dpi=150)
    plt.close()

    print(f"\nCharts saved in: {OUTPUT_DIR}")


def export_product_summary(df):
    OUTPUT_DIR.mkdir(exist_ok=True)
    summary = (
        df.groupby("Product", as_index=False)
        .agg(Total_Quantity=("Quantity", "sum"), Total_Sales=("Sales", "sum"))
        .sort_values("Total_Sales", ascending=False)
    )
    summary.to_csv(OUTPUT_DIR / "product_sales_summary.csv", index=False)
    print("Product summary saved to outputs/product_sales_summary.csv")


def main():
    try:
        sales_df = load_sales_data()
    except (FileNotFoundError, ValueError) as error:
        print(f"Unable to load sales data: {error}")
        return

    if sales_df.empty:
        print("No valid sales records found.")
        return

    display_summary(sales_df)
    create_charts(sales_df)
    export_product_summary(sales_df)


if __name__ == "__main__":
    main()
