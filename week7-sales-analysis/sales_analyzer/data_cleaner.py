import pandas as pd
import numpy as np

def clean_data(df):
    print("Cleaning Data...")

    df = df.drop_duplicates()

    numeric_cols = df.select_dtypes(include=[np.number]).columns
    for col in numeric_cols:
        df[col] = df[col].fillna(df[col].median())

    cat_cols = df.select_dtypes(include=['object']).columns
    for col in cat_cols:
        df[col] = df[col].fillna(df[col].mode()[0])

    if 'order_date' in df.columns:
        df['order_date'] = pd.to_datetime(df['order_date'])

    print("Data Cleaned")
    return df