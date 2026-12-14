import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

with open("data/bird.csv") as f:
    df = pd.read_csv(f)
    correlation = round(df["huml"].corr(df["feml"]), 2)
    print(correlation)
    fig, ax = plt.subplots()
    ax.scatter(df["huml"], df["feml"])
    ax.set_title(f"Scatter plot of Humerus length vs Femur length (Correlation: {correlation})")
    ax.set_xlabel("Humerus length")
    ax.set_ylabel("Femur length")
    fig.savefig("results/q5_scatterplot.png")
    plt.show()
