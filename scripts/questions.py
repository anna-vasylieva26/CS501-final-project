import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Question 1. What are the min, max and median of the numerical columns? 
df = pd.read_csv("data/bird.csv")
q1 = df.describe().loc[["min", "max", "50%"]]
q1.to_csv("results/q1_answer.csv", index=True)
# Question 2. Which are the top 3 and bottom 3 rows by a numeric column?
q2_top = df.sort_values("feml", ascending=False).head(3)[["type", "feml"]]
q2_bottom = df.sort_values("feml", ascending=True).head(3)[["type", "feml"]]
q2_top.to_csv("results/q2_top.csv", index = False)
q2_bottom.to_csv("results/q2_bottom.csv", index = False)
# Question 3. How many rows per category, and the mean of a numeric column per category?
q3 = df.groupby("type")["ulnal"].mean()
q3.to_csv("results/q3_answer.csv", index = True)
# Question 4. How many rows meet a condition you choose? What % of all rows?
q4 = df[df["huml"]>100]
q4.to_csv("results/q4_answer.csv", index = False)
print(f"How many rows that satisfy the confition: {len(q4)}")
print(f"How many rows that satisfy a condition (percentage): {len(q4)/len(df)*100}")
# Question 5. 
correlation = round(df["huml"].corr(df["feml"]), 2)
print(correlation)
# proceed to the scripts/plots.py to create the scatter plot for q5.
# My research question 1: 
# What are the mean width of the Tarsometatarsus bone for each bird type?
mean_tar = df.groupby("type")["tarw"].mean()
mean_tar.to_csv("results/q6_answer.csv", index = True)
print(mean_tar)
#proceed to the scripts/plots.py to create the bar chart for research Q1
# research qustion 2. 
# Do wading bird have bigger ration of leg size to wing size?
df["leg_wing_ratio"] = df["tibl"] / df["huml"]

q7 = (
    df.groupby("type")["leg_wing_ratio"]
    .mean()
    .sort_values(ascending=False)
    .rename("mean_ratio")
)
print(q7)
q7.to_csv("results/q7_answer.csv")
#To see the plot proceed to the plots.py 
