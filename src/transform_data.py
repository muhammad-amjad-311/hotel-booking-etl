import pandas as pd

def transform_data():
    df = pd.read_csv("data/hotel_bookings.csv")

    df = df.drop_duplicates()

    df["children"] = df["children"].fillna(0)
    df["country"] = df["country"].fillna("Unknown")
    df["agent"] = df["agent"].fillna(0)
    df["company"] = df["company"].fillna(0)

    df["reservation_status_date"] = pd.to_datetime(
        df["reservation_status_date"]
    )

    print("Original Dataset: 119390")
    print("After Transformation:", len(df))
    print("Remaining Missing Values:", df.isnull().sum().sum())
    print("Remaining Duplicates:", df.duplicated().sum())

    return df