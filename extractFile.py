import pandas as pd

def extract_file(file_path):
    try:
        db = pd.read_csv(file_path)
    except pd.errors.EmptyDataError as error:
        raise ValueError("Dataset is empty file")
    if db.empty:
        raise ValueError("Database file is empty")
    return db