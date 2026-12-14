import requests
import os
import pandas as pd
import zipfile 

url = "https://www.kaggle.com/api/v1/datasets/download/zhangjuefei/birds-bones-and-living-habits"
auth = (os.environ["KAGGLE_USERNAME"], os.environ["KAGGLE_KEY"])
response = requests.get(url, auth=auth)
response.raise_for_status()

with open("data/birds.zip", "wb") as f:
    f.write(response.content)

with zipfile.ZipFile("data/birds.zip") as z:
    print(z.namelist())
    z.extractall("data")
                 
df = pd.read_csv("data/bird.csv")
print(df.head())