import pandas as pd

def explore_data(df):
    print("How many rows and columns?")
    print(df.shape)       # how many rows and columns?
    print("Which columns are numbers, which are text?")
    print(df.dtypes)             # which columns are numbers, which are text?
    print("How the data looks like? (First 5 rows)")
    print(df.head())             # what does it look like?
    print("How many missing values and where are they?")
    print(df.isna().sum())       # missing values per column
    print("How many categories are in the data?")    
    print(df.columns.unique())   # which categories are there?
