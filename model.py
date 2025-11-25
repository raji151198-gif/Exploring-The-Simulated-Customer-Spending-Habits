import pandas as pd
import numpy as np

def generate_data(n=1000):
    np.random.seed(42)
    customer_id = np.arange(1, n+1)
    age = np.random.randint(18, 76, n)
    income = np.random.normal(50, 15, n).clip(10, 150)
    spending = (income * 1.2 + np.random.normal(0, 10, n)).clip(0, 100)

    return pd.DataFrame({
        "CustomerID": customer_id,
        "Age": age,
        "AnnualIncome": income,
        "MonthlySpendingScore": spending
    })
