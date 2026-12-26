
import pandas as pd
import pyodbc
from transform_data import transform_data


# PART 1: Get cleaned data from transformation file
df = transform_data()


# PART 2: Connect Python with SQL Server
conn = pyodbc.connect(
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=ALGH\\SQLEXPRESS;"
    "DATABASE=HotelBookingDB;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

print("SQL Server Connected Successfully!")


# PART 3: Create SQL Server cursor
cursor = conn.cursor()


# PART 4: Automatically detect columns and generate SQL data types
columns = []

for column, dtype in df.dtypes.items():

    column_name = str(column).replace("]", "]]")

    if pd.api.types.is_integer_dtype(dtype):
        sql_type = "BIGINT"

    elif pd.api.types.is_float_dtype(dtype):
        sql_type = "FLOAT"

    elif pd.api.types.is_datetime64_any_dtype(dtype):
        sql_type = "DATETIME2"

    else:
        sql_type = "NVARCHAR(255)"

    columns.append(f"[{column_name}] {sql_type}")


# PART 5: Automatically create SQL Server table
create_table_query = f"""
IF OBJECT_ID('dbo.hotel_bookings', 'U') IS NOT NULL
    DROP TABLE dbo.hotel_bookings;

CREATE TABLE dbo.hotel_bookings (
    {', '.join(columns)}
);
"""

cursor.execute(create_table_query)
conn.commit()

print("SQL Table Created Successfully!")


# PART 6: Prepare cleaned data for SQL Server
clean_df = df.astype(object).where(pd.notna(df), None)

rows = [
    tuple(
        value.to_pydatetime()
        if isinstance(value, pd.Timestamp)
        else value.item()
        if hasattr(value, "item")
        else value
        for value in row
    )
    for row in clean_df.itertuples(index=False, name=None)
]


# PART 7: Generate automatic INSERT query
column_names = ", ".join(
    f"[{str(column).replace(']', ']]')}]"
    for column in df.columns
)

placeholders = ", ".join(["?"] * len(df.columns))

insert_query = f"""
INSERT INTO dbo.hotel_bookings ({column_names})
VALUES ({placeholders})
"""


# PART 8: Load all records into SQL Server
cursor.fast_executemany = True

cursor.executemany(insert_query, rows)
conn.commit()

print("Data Loaded Successfully!")
print("Total Records Loaded:", len(rows))


# PART 9: Close SQL Server connection
cursor.close()
conn.close()

print("SQL Server Connection Closed!")
