import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os
from questions import tar_bone_width, leg_wing_ratio

path = "results"
def prepare_folder(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)

#First plot. 

def plot_correlation_scatter(df, x_column, y_column, title, x_label, y_label, path):
    prepare_folder(path)
    fig, ax = plt.subplots()
    ax.scatter(df[x_column], df[y_column])
    ax.set_title(title)
    ax.set_xlabel(x_label)
    ax.set_ylabel(y_label)
    fig.savefig(path)
    plt.close(fig)


#Second plot. For the frist personal research question. 
def plot_mean_barchart(mean_tar):
    fig, ax = plt.subplots()
    ax.bar(mean_tar.index, mean_tar.values)
    ax.set_title("Mean Tarsometatarsus width for different types of birds")
    ax.set_xlabel("Type of Bird")
    ax.set_ylabel("Mean (mm)")
    fig.savefig("results/q6_barchart.png")
    plt.close(fig)

#Third plot. For the second personal research question.
def plot_bone_ratio_barchart(mean_ratio):
    fig, ax = plt.subplots()
    ax.bar(mean_ratio.index, mean_ratio.values)
    ax.set_title("Mean tibia-to-humerus length ratio for different types of birds")
    ax.set_xlabel("Type of bird")
    ax.set_ylabel("Mean ratio (tibia length / humerus length)")
    fig.savefig("results/q7_barchart.png")
    plt.close(fig)

