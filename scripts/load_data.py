import os
import pandas as pd

data_path = "data/bird.csv"

def load_birds(data_path): 
    if not os.path.exists(data_path):
        print(f"Data file {data_path} was not found. Please make sure you fetched the data")
        return None
    return pd.read_csv(data_path)
