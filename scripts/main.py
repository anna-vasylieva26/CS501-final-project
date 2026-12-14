# scripts/main.py
from load_data import load_birds
from explore import explore_data
from questions import correlation, top_and_bottom, min_max_median, mean_per_type, rows_for_condition, tar_bone_width, leg_wing_ratio

from plots import plot_correlation_scatter, plot_mean_barchart, plot_bone_ratio_barchart

df = load_birds("data/bird.csv")
if df is None:
    raise SystemExit 
explore_data(df)

min_max_median(df)
top_and_bottom(df, column="feml", n=3)
mean_per_type(df, category="type", value="ulnal")
rows_for_condition(df, column="huml", threshold=100)
correlation_value = correlation(df, column_a="huml", column_b="feml")
mean_tar = tar_bone_width(df)
mean_ratio = leg_wing_ratio(df)

plot_correlation_scatter(df, x_column="huml", y_column="feml",
    title=f"Humerus length vs femur length (correlation: {correlation_value})",
    x_label="Humerus length (mm)", y_label="Femur length (mm)",
    path="results/q5_scatterplot.png")

plot_mean_barchart(mean_tar)

plot_bone_ratio_barchart(mean_ratio)