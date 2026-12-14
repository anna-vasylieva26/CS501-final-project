# scripts/main.py
from load_data import load_genes
from explore import describe_data
from questions import top_and_bottom, count_per_category
from plots import plot_length_histogram

df = load_genes("data/genes.csv")

describe_data(df)
top_and_bottom(df, column="length", n=3)
count_per_category(df, category="chromosome", value="length")
plot_length_histogram(df, "results/length_histogram.png")