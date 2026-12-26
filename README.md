# Hotel Booking ETL Pipeline

An end-to-end ETL (Extract, Transform, Load) project using Python, Pandas, and Microsoft SQL Server to clean, transform, and load real-world hotel booking data.

## Project Overview

This project processes the Hotel Booking Demand dataset containing 119,390 records and 32 columns.

The pipeline performs data inspection, cleaning, transformation, and loading into Microsoft SQL Server for further analysis.

## Technologies Used

- Python
- Pandas
- PyODBC
- Microsoft SQL Server
- SQL Server Management Studio (SSMS)
- Git & GitHub

## Project Structure

```text
hotel-booking-etl/
│
├── data/
│   └── hotel_bookings.csv
│
├── src/
│   ├── inspect_data.py
│   ├── transform_data.py
│   └── load_data.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

## ETL Process

### 1. Extract
- Read hotel booking data from a CSV file using Pandas.
- Inspect dataset structure, columns, data types, and missing values.

### 2. Transform
- Remove duplicate records.
- Handle missing values.
- Replace missing children values with 0.
- Replace missing country values with "Unknown".
- Handle missing agent and company values.
- Convert reservation status dates into datetime format.

### 3. Load
- Connect Python to Microsoft SQL Server using PyODBC.
- Automatically detect DataFrame column types.
- Generate SQL Server table structure dynamically.
- Load cleaned records into SQL Server using `executemany()` and `fast_executemany`.

## Dataset Information

| Description | Records |
|---|---:|
| Original Records | 119,390 |
| Records After Cleaning | 87,396 |
| Removed Duplicate Records | 31,994 |
| Remaining Missing Values | 0 |
| Remaining Duplicates | 0 |

## SQL Analysis

After loading the data into SQL Server, SQL queries were used to analyze:

- Total hotel bookings
- Booking cancellation analysis
- Average Daily Rate (ADR)
- Country-wise booking distribution
- Monthly booking trends
- Average length of stay
- Repeat guest analysis

## Installation & Setup

### 1. Clone Repository

```bash
git clone https://github.com/muhammad-amjad-311/hotel-booking-etl.git
```

### 2. Navigate to Project

```bash
cd hotel-booking-etl
```

### 3. Create Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate Virtual Environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure SQL Server

- Install Microsoft SQL Server and SSMS.
- Create a database named `HotelBookingDB`.
- Install Microsoft ODBC Driver 18 for SQL Server.
- Configure the SQL Server connection in `src/load_data.py` according to your local SQL Server instance.

### 7. Run the ETL Pipeline

From the project root directory:

```bash
python src/load_data.py
```

The pipeline will clean the dataset, create the SQL Server table, and load the transformed records.

## Project Results

Successfully processed 119,390 original records and loaded 87,396 cleaned records into Microsoft SQL Server.

The project demonstrates practical ETL development, data cleaning, Python-SQL Server integration, and SQL-based data analysis.

## Author

GitHub: https://github.com/muhammad-amjad-311
