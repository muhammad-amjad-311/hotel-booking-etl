import pandas as pd

df = pd.read_csv("data/hotel_bookings.csv")

print("Shape is given")
print( df.shape)

print("\nColumns are :")
print(df.columns.tolist())

print("\nFirst 5 Records:")
print(df.head())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:", df.duplicated().sum())


print("\nData Types:")
print(df.dtypes)