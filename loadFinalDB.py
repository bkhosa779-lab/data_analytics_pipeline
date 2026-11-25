import pandas as pd
from cleanFile import clean_file
import numpy as np
import sqlalchemy

#STEP 1: LOAD DATA
#READ cleaned dataset INTO dataframe
try:
    loadedDB = clean_file("fileDB.csv")
except clean_file("fileDB.csv").errors.EmptyDataError as e:
    raise ValueError(f"Error loading cleaned data: {e}")
def loaded_file(loadedDB):
#STEP 2: PREPARE DATA FOR EXPORT
#CHECK column names
#CHECK data types
#CHECK missing values
#CHECK duplicate records
  loadedDB.to_numeric(loadedDB["amount"], errors="coerce")
  loadedDB.to_datetime(loadedDB["created_at"], errors="coerce")
  loadedDB.to_numeric(loadedDB["count"], errors="coerce")

#STEP 3: SELECT EXPORT FORMAT
#IF destination is Power bi or Tableau:
#SELECT csv OR parquet FORMAT
#ELSE IF destination is sql database:
#SELECT sql TABLE FORMAT
  export_format = "csv"
  if export_format == "csv":
       loadedDB.to_csv("exported_data.csv", index=False)
  elif export_format == "parquet":
       loadedDB.to_parquet("exported_data.parquet", index=False)
  elif export_format == "sql":
       loadedDB.to_sql("exported_data", con=sqlalchemy.create_engine('sqlite:///exported_data.db'), if_exists='replace', index=False)
  else:
       raise ValueError("Unsupported export format.")
  
#STEP 4: EXPORT DATA
#SPECIFY destination file path
#SPECIFY file name
#SPECIFY write mode (overwrite or append)
#IF csv:
#USE .to_csv()
#ELSE IF parquet:
#USE .to_parquet()
#ELSE IF sql:
#USE .to_sql()
  destination = "C:/Users/bkhosa/Documents/"
  file_name = "fileDB"
  mode  = "w"
  if export_format == "csv":
     loaded.to_csv(fileDb)
  
    
# STEP 5: VERIFY EXPORT
#CHECK if exported file exists
#LOAD exported file again
#COMPARE original and exported data

    # STEP 6: CONNECT TO BI TOOL
    #IF Power bi:
       # OPEN Power BI Desktop
        #SELECT Get Data
        #SELECT CSV OR PARQUET
        #IMPORT exported file
        #CHECK data types
        #TRANSFORM DATA IF NECESSARY
        #LOAD DATA
        #CREATE VISUALISATIONS

    #ELSE IF tableau:
     #   OPEN tableau Desktop
      #  SELECT Connect
       # SELECT Text File OR Parquet
        #IMPORT exported file
        #CHECK data types
        #CREATE WORKSHEET
        #CREATE VISUALISATIONS

    # STEP 7: SAVE AND REFRESH
    #SAVE BI PROJECT
    #REFRESH DATA WHEN SOURCE CHANGES

#END
