import requests
import os
import zipfile 

url = "https://www.kaggle.com/api/v1/datasets/download/zhangjuefei/birds-bones-and-living-habits"
auth = (os.environ["KAGGLE_USERNAME"], os.environ["KAGGLE_KEY"])
os.makedirs("data", exist_ok=True)
response = requests.get(url, auth=auth)
response.raise_for_status()

with open("data/birds.zip", "wb") as f:
    f.write(response.content)

with zipfile.ZipFile("data/birds.zip") as z:
    print(z.namelist())
    z.extractall("data")
