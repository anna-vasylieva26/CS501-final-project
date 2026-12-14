import pandas as pd

# Question 1. What are the min, max and median of the numerical columns? 
with open("data/bird.csv") as f:
    df = pd.read_csv(f)
    q1 = df.describe().loc[["min", "max", "50%"]]
    q1.to_csv("results/q1_answer.csv", index=False)