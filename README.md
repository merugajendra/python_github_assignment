Course: ISM 2411
Creator: Meru Gajendra

Code Purpose: this code cleans raw data by loading the data, removing whitespaces, handles missing values, changes column names, and removes unessecassy rows. 

Structure of Code:
data 
    raw
        sales_data_raw.csv
    processed
        sales_data_clean.csv
src
    data_cleaning.py
README.md
reflection.md

How to run:
1. make sure you installed pandas 
2. run the script 
3. check the output (preview will be shown in the terminal)

What each function does: 
1. def load_data(file_path):Loads data from a CSV file into a pandas DataFrame.
2. def clean_column_names(df): Standardizes column names to lowercase and replaces spaces with underscores.
3. def clean_column_names(df): Standardizes column names to lowercase and replaces spaces with underscores.
4. def convert_string_to_numeric(df): Converts strings such as price and quanity to numeric values to I can later remove any balnks in the rows should they not have a postive number. 
5. def handle_missing_values(df): Handles missing values by filling them with appropriate defaults or dropping them.
6. def no_whitespace(df): This basically removes any whitespaces from the code. 
7. def remove_useless_rows(df): Takes out any rows that do not have a postive value attacted to the price or the quantity. 


