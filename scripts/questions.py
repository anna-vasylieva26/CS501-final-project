import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

results_folder = 'results'

def save(table, filename, index=True):
    os.makedirs(results_folder, exist_ok=True)
    table.to_csv(f"{results_folder}/{filename}", index=index)
# Question 1. What are the min, max and median of the numerical columns? 
def min_max_median(df):
    answer = df.describe().loc[["min", "max", "50%"]]
    save(answer, "q1_answer.csv")
    return answer
# Question 2. Which are the top 3 and bottom 3 rows by a numeric column?
def top_and_bottom(df, column, n):
    top = df.sort_values(column, ascending=False).head(n)[["id", "type", column]]
    bottom = df.sort_values(column, ascending=True).head(n)[["id", "type", column]]
    save(top, "q2_top.csv", index=False)
    save(bottom, "q2_bottom.csv", index=False)
    return top, bottom
# Question 3. How many rows per category, and the mean of a numeric column per category?
def mean_per_type(df, category, value):
    answer = df.groupby(category)[value].agg(["count", "mean"]).round(2)
    save(answer, "q3_answer.csv")
    return answer
# Question 4. How many rows meet a condition you choose? What % of all rows?
def rows_for_condition(df, column, threshold):
    count = int((df[column] > threshold).sum())
    percent = round(count / len(df) * 100, 2)
    print(f"Rows with {column} > {threshold}: {count} ({percent}% of all rows)")
    summary = pd.DataFrame({"count": [count], "percent": [percent]})
    save(summary, "q4_answer.csv", index=False)
    return count, percent
# Question 5. 
def correlation(df, column_a, column_b):
    correlation = round(df[column_a].corr(df[column_b]), 2)
    print(f"Correlation of {column_a} and {column_b}: {correlation}")
    return correlation
# proceed to the scripts/plots.py to create the scatter plot for q5.
# My research question 1: 
# What are the mean width of the Tarsometatarsus bone for each bird type?
def tar_bone_width(df):
    answer = df.groupby("type")["tarw"].mean().round(2).rename("mean_tarw")
    save(answer, "q6_answer.csv")
    return answer
#proceed to the scripts/plots.py to create the bar chart for research Q1
# research qustion 2. 
# Do wading bird have bigger ration of leg size to wing size?
def leg_wing_ratio(df):
    """Own question 2: mean ratio of tibia length to humerus length per type."""
    with_ratio = df.assign(leg_wing_ratio=df["tibl"] / df["huml"])
    answer = (
        with_ratio.groupby("type")["leg_wing_ratio"]
        .mean()
        .sort_values(ascending=False)
        .rename("mean_ratio")
    )
    save(answer, "q7_answer.csv")
    return answer
#To see the plot proceed to the plots.py 
