import pandas as pd

def basic_stats(df):
    return {
        "Total Sales": df['total_amount'].sum(),
        "Average Order": df['total_amount'].mean(),
        "Total Orders": len(df),
        "Unique Customers": df['customer_id'].nunique()
    }

def sales_by_category(df):
    return df.groupby('category')['total_amount'].sum().sort_values(ascending=False)

def monthly_trend(df):
    df['month'] = df['order_date'].dt.to_period('M')
    return df.groupby('month')['total_amount'].sum()

def top_products(df):
    return df.groupby('product')['total_amount'].sum().sort_values(ascending=False).head(5)