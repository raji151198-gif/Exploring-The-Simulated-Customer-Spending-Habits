import pandas as pd

def clean_and_transform(df):
    df = df.dropna()
    bins = [18, 35, 55, 75]
    labels = ["Young Adult", "Middle Aged", "Senior"]
    df["AgeGroup"] = pd.cut(df["Age"], bins=bins, labels=labels, right=True)
    return df
