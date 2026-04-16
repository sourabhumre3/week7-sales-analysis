from sales_analyzer.data_loader import load_data
from sales_analyzer.data_cleaner import clean_data
from sales_analyzer.analyzer import basic_stats, sales_by_category, monthly_trend, top_products
from sales_analyzer.visualizer import plot_sales_trend, plot_category
from sales_analyzer.reporter import generate_report, print_report


def main():
    # File path
    file_path = "data/raw/sales_data.csv"

    # Step 1: Load Data
    df = load_data(file_path)
    if df is None:
        return

    # Step 2: Clean Data
    df = clean_data(df)

    # Step 3: Analysis
    stats = basic_stats(df)
    category = sales_by_category(df)
    monthly = monthly_trend(df)
    top_prod = top_products(df)

    # Step 4: Visualization
    plot_sales_trend(monthly)
    plot_category(category)

    # Step 5: Generate Excel Report
    generate_report(stats, category, monthly, top_prod)

    # Step 6: Print Report in Terminal
    print_report(df, stats, category, monthly)


if __name__ == "__main__":
    main()