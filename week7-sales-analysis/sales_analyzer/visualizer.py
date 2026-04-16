import matplotlib.pyplot as plt
import os

def plot_sales_trend(monthly_data):
    os.makedirs("data/reports", exist_ok=True)

    plt.figure()
    monthly_data.plot(kind='line')
    plt.title("Monthly Sales Trend")
    plt.savefig("data/reports/monthly_trend.png")
    plt.close()

def plot_category(category_data):
    plt.figure()
    category_data.head(5).plot(kind='bar')
    plt.title("Top Categories")
    plt.savefig("data/reports/category.png")
    plt.close()