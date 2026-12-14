import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv("data/bird.csv")
correlation = round(df["huml"].corr(df["feml"]), 2)
print(correlation)
fig, ax = plt.subplots()
ax.scatter(df["huml"], df["feml"])
ax.set_title(f"Scatter plot of Humerus length vs Femur length (Correlation: {correlation})")
ax.set_xlabel("Humerus length")
ax.set_ylabel("Femur length")
fig.savefig("results/q5_scatterplot.png")
plt.show()

#Second plot. For the frist personal research question. 
mean_tar = df.groupby("type")["tarw"].mean()
fig, ax = plt.subplots()
ax.bar(mean_tar.index, mean_tar.values)
ax.set_title("Mean Tarsometatarsus width for different types of birds")
ax.set_xlabel("Type of Bird")
ax.set_ylabel("Mean (mm)")
fig.savefig("results/q6_barchart.png")
plt.show()

#Third plot. For the second personal research question.
df["leg_wing_ratio"] = df["tibl"] / df["huml"]
mean_ratio = df.groupby ("type")["leg_wing_ratio"].mean()
fig, ax = plt.subplots()
ax.bar(mean_ratio.index, mean_ratio.values)
ax.set_title("Mean Leg-to-Wing length ratio for different types of birds")
ax.set_xlabel("Type of Bird")
ax.set_ylabel("Mean (mm)")
fig.savefig("results/q7_barchart.png")
plt.show()