import os
from analysis import analyze_data
import pandas as pd

DATABASE_HOST = os.getenv('DATABASE_HOST', 'localhost')
DATABASE_PORT = int(os.getenv('DATABASE_PORT', 5432))
DATABASE_NAME = os.getenv('DATABASE_NAME', 'mydatabase')
DATABASE_USER = os.getenv('DATABASE_USER', 'myuser')
DATABASE_PASSWORD = os.getenv('DATABASE_PASSWORD', 'mypassword')

INPUT_DATA = "file_path.csv"
OUTPUT_DATA = analyze_data(INPUT_DATA)

SOURCE_TABLE = "raw_sales"
OUTPUT_TABLE = "sales_summary"

API_KEY = os.getenv("API_KEY", "")
