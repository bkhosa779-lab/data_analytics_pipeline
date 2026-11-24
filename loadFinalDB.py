import pandas as pd
from cleanFile import clean_file

#STEP 1: LOAD DATA
#READ cleaned dataset INTO dataframe
cleaned_db = clean_file("fileDB.csv")

#STEP 2: PREPARE DATA FOR EXPORT
#CHECK column names
#CHECK data types
#CHECK missing values
#CHECK duplicate records

    // STEP 3: SELECT EXPORT FORMAT
    IF destination is Power BI or Tableau:
        SELECT CSV OR PARQUET FORMAT

    ELSE IF destination is SQL database:
        SELECT SQL TABLE FORMAT

    // STEP 4: EXPORT DATA
    SPECIFY destination file path
    SPECIFY file name
    SPECIFY write mode (overwrite or append)

    IF CSV:
        USE .to_csv()

    ELSE IF PARQUET:
        USE .to_parquet()

    ELSE IF SQL:
        USE .to_sql()

    // STEP 5: VERIFY EXPORT
    CHECK if exported file exists
    LOAD exported file again
    COMPARE original and exported data

    // STEP 6: CONNECT TO BI TOOL
    IF Power BI:
        OPEN Power BI Desktop
        SELECT Get Data
        SELECT CSV OR PARQUET
        IMPORT exported file
        CHECK data types
        TRANSFORM DATA IF NECESSARY
        LOAD DATA
        CREATE VISUALISATIONS

    ELSE IF Tableau:
        OPEN Tableau Desktop
        SELECT Connect
        SELECT Text File OR Parquet
        IMPORT exported file
        CHECK data types
        CREATE WORKSHEET
        CREATE VISUALISATIONS

    // STEP 7: SAVE AND REFRESH
    SAVE BI PROJECT
    REFRESH DATA WHEN SOURCE CHANGES

END
