import requests
import os
import zipfile 


url = "https://www.kaggle.com/api/v1/datasets/download/zhangjuefei/birds-bones-and-living-habits"
username = os.environ.get("KAGGLE_USERNAME")
key = os.environ.get("KAGGLE_KEY")

if not username or not key:
    raise SystemExit("You have to set KAGGLE_USERNAME and KAGGLE_KEY environment variables first.")
auth = (username, key)
os.makedirs("data", exist_ok=True)

response = requests.get(url, auth=(username, key))
response.raise_for_status()

with open("data/birds.zip", "wb") as f:
    f.write(response.content)

with zipfile.ZipFile("data/birds.zip") as z:
    print(z.namelist())
    z.extractall("data")
