import pandas as pd
from model import generate_data
from preprocessor import clean_and_transform

def main():
    df = generate_data()
    df = clean_and_transform(df)
    print(df.head())

if __name__ == "__main__":
    main()
