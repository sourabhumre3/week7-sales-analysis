import pandas as pd

# ✅ Excel Report
def generate_report(stats, category, monthly, top_products):
    with pd.ExcelWriter("data/reports/report.xlsx") as writer:

        pd.DataFrame([stats]).to_excel(writer, sheet_name="Summary")

        category.to_excel(writer, sheet_name="Category")

        monthly.to_excel(writer, sheet_name="Monthly")

        top_products.to_excel(writer, sheet_name="Top Products")

    print("Excel Report Generated ✅")


# ✅ Terminal Report
def print_report(df, stats, category, monthly):

    print("\n📊 SALES DATA ANALYSIS REPORT")
    print("="*35)

    start = df['order_date'].min().strftime('%b %Y')
    end = df['order_date'].max().strftime('%b %Y')
    print(f"\n📅 Analysis Period: {start} - {end}")

    print("\n📈 BASIC STATISTICS:")
    print(f"- Total Sales: ₹{stats['Total Sales']:.2f}")
    print(f"- Total Orders: {stats['Total Orders']}")
    print(f"- Average Order Value: ₹{stats['Average Order']:.2f}")
    print(f"- Unique Customers: {stats['Unique Customers']}")

    print("\n🏆 TOP PRODUCT CATEGORIES:")
    top_cat = category.head(5)
    total_sales = category.sum()

    for i, (cat, val) in enumerate(top_cat.items(), 1):
        percent = (val / total_sales) * 100
        print(f"{i}. {cat}: ₹{val:.0f} ({percent:.1f}%)")

    print("\n📅 MONTHLY TRENDS:")
    highest = monthly.idxmax()
    lowest = monthly.idxmin()

    print(f"- Highest Sales Month: {highest} (₹{monthly.max():.0f})")
    print(f"- Lowest Sales Month: {lowest} (₹{monthly.min():.0f})")
    print(f"- Average Monthly Sales: ₹{monthly.mean():.2f}")

    growth = monthly.pct_change() * 100
    best_growth = growth.idxmax()
    print(f"- Best Growth Month: {best_growth} (+{growth.max():.1f}%)")

    print("\n👥 CUSTOMER INSIGHTS:")
    repeat = df['customer_id'].value_counts()
    repeat_customers = (repeat > 1).sum()
    total_customers = df['customer_id'].nunique()

    percent_repeat = (repeat_customers / total_customers) * 100
    avg_customer_value = stats['Total Sales'] / total_customers

    print(f"- Repeat Customers: {repeat_customers} ({percent_repeat:.1f}%)")
    print(f"- Average Customer Value: ₹{avg_customer_value:.2f}")

    print("\n💰 RECOMMENDATIONS:")
    print("1. Focus marketing on top categories")
    print("2. Improve customer retention programs")
    print("3. Run seasonal promotions")
    print("4. Expand high-performing products")