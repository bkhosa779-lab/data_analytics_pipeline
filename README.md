# data_analytics_pipeline
This is a data analytics pipeline that receives variety of data not specified in this time and cleans it to provide useful information.
Flow of the pipeline: Extract->Clean->Transform->Analyze->Load

Extract File
-import pandas
-#load dataset
import pandas as db
db = pd.read_csv("")

Clean File
-clean duplicates, mismatch, unwanted charecters and others
db = db.drop_duplicates("")
-Missing: Handling missing/null values (.dropna() or .fillna()),
- data type casting (converting strings to datetime, float, or int), 
-standardizing column names (e.g., snake_case)

Transform File
-Categorize the information to make it easier to request certain data/or something along those lines
-Feature engineering (creating new calculated columns), filtering/slicing irrelevant rows, and merging/joining multiple tables if applicable

Analyze Data file
-use .groupby() to analyze and summary
-this file is to get information 
-use .corr() to understand correaltion
-Summary statistics (.describe()), outlier detection,
-output format (specifying whether it returns a dictionary of metrics, summary DataFrames, or saves charts/reports).
-return

Config File
-store file paths
-database credentials
-api keys
-table names 

Requirement Text file
-list of what other users might need for when cloning this repos in other words "pulling"

utils file
-this is a helper file for recording function pipeline runs
-track errors

Load File
-use the .to_csv() functions
-Destination target (exporting to CSV/Parquet,
-pushing to a SQL database, or loading into a BI tool) and write mode (whether it overwrites or appends new data)
-these is use to conver file into power bi/tableu

Automate File 
-this file is used to automate the pipeline autonomously
-run them sequentially

This Project hopefully showcases my use of git control, ai help, and me just controls, oversight on things
