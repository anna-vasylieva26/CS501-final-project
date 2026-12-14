import pandas as pd

df.shape              # how many rows and columns?
df.dtypes             # which columns are numbers, which are text?
df.head()             # what does it look like?
df.isna().sum()       # missing values per column
df["column"].unique() # which categories are there?