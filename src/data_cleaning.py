'''Data Cleaning Script
purpose: This script contains functions to clean and preprocess raw data for analysis. The requirements of this script is to standardize column names, removes whitspeaces, handles missing values, and takes out invalid entries. cleans the data from sales_data_raw.csv.'''
import pandas as pd
def load_data(file_path):
    '''Loads data from a CSV file into a pandas DataFrame.'''
    return pd.read_csv(file_path)


def clean_column_names(df):
    '''Standardizes column names to lowercase and replaces spaces with underscores.'''
    df.columns = df.columns.str.lower().str.strip().str.replace(' ', '_')
    return df\
    
def convert_string_to_numeric(df):
    '''converts strings such as price and quanity to numeric values to I can later remove any balnks in the rows should they not have a postive number'''
    df['price'] = pd.to_numeric(df['price'], errors='coerce')
    df['qty'] = pd.to_numeric(df['qty'], errors='coerce')
    return df

def handle_missing_values(df):
    '''Handles missing values by filling them with appropriate defaults or dropping them.'''
    df = df.dropna(subset=['price', 'qty'])
    return df

def no_whitespace(df):
    '''this basically removes any whitespaces from the code'''
    df['prodname'] = df['prodname'].str.strip()
    df['category'] = df['category'].str.strip()
    return df

def remove_useless_rows(df):
    '''takes out any rows that do not have a postive value attacted to the price or the quantity'''
    df = df[(df['price'] > 0) & (df['qty'] > 0)]
    return df

#this is copied from canvas
if __name__ == "__main__":

    import os
    os.makedirs("data/processed", exist_ok=True)
    raw_path = "data/raw/sales_data_raw.csv"
    cleaned_path = "data/processed/sales_data_clean.csv"

    df_raw = load_data(raw_path)
    df_clean = clean_column_names(df_raw)
    df_clean = handle_missing_values(df_clean)
    df_clean = convert_string_to_numeric(df_clean)
    df_clean = remove_useless_rows(df_clean)
    df_clean = no_whitespace(df_clean)
    df_clean.to_csv(cleaned_path, index=False)
    print("Cleaning complete. First few rows:")
    print(df_clean.head())

    
