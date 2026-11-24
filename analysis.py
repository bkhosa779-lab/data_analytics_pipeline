#IMPORT pandas AS pd,IMPORT numpy AS np
import pandas as pd
import numpy as np
from cleanFile import clean_file


#STEP 1: LOAD THE DATASET
 #READ data file INTO dataframe
 #DISPLAY first 5 rows
 #DISPLAY number of rows and columns
 #DISPLAY column names
def analyze_data(file_path):
    raw_data = pd.read_csv(file_path)
    cleaned_db = clean_file(raw_data) 
    if cleaned_db.empty:
        raise ValueError("DATASET is empty!!")
    print(cleaned_db.head())
    db_shape = cleaned_db.shape
    print(db_shape)
    db_columns = cleaned_db.columns
    print(db_columns)
    
#STEP 2: SUMMARY STATISTICS
 #CALCULATE descriptive statistics using describe()
 #CHECK missing values
 #CHECK data types
    #db_dataSet = cleaned_db.dtypes
    if cleaned_db.isnull().values.any():
        raise ValueError(f"DataSet has missing values {cleaned_db.isnull().sum().sum()}")
    
    elif not pd.api.types.is_numeric_dtype(cleaned_db["amount"]):
        raise ValueError("Dataset has inconsitent data type.")
    print(cleaned_db.describe())
    
#STEP 3: GROUP DATA
 #GROUP dataset BY a categorical column
 #CALCULATE mean, sum, count and other statistics
 #DISPLAY grouped summary
    grouped_db = cleaned_db.groupby("Customer_id")["amount"].agg(
        ["mean", "sum", "count", "min", "max"])
    print(grouped_db)
    
#STEP 4: CORRELATION ANALYSIS
    #SELECT numerical columns
    #CALCULATE correlation matrix using corr()
    #DISPLAY correlation matrix  
    cleaned_db.count()
    correlation = cleaned_db.corr(numeric_only=True)
    print(correlation)
    
    
        #STEP 5: OUTLIER DETECTION
        #CALCULATE Q1 (25th percentile)
        #CALCULATE Q3 (75th percentile)
        #CALCULATE IQR = Q3 - Q1  
        #LOWER BOUND = Q1 - 1.5 * IQR
        #UPPER BOUND = Q3 + 1.5 * IQR
        #IDENTIFY values below lower boundIDENTIFY values above upper bound
    q1 = cleaned_db["amount"].quantile(0.25)
    q3 = cleaned_db["amount"].quantile(0.75)
    iqr = q3 - q1 
    lower_bound = q1 - (1.5*iqr)
    upper_bound = q3 + (1.5*iqr)
    outlier = cleaned_db[(cleaned_db["amount"] < lower_bound) |
        (cleaned_db["amount"] > upper_bound)
        ]

#STEP 6: RETURN RESULTS
    #STORE results in a dictionary
    #RETURN summary statistics
    #RETURN grouped analysis
    #RETURN correlation matrix
    #RETURN outlier information    
    
    results = {"summary" : cleaned_db.describe(), "Group analysis": grouped_db,
"correlation matrix": correlation, "OUTLIER": outlier}
    return results
    
    
    
    
    