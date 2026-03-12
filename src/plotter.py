from pathlib import Path

from bokeh.io import output_file, save
from bokeh.plotting import figure
from bokeh.palettes import Category10


class Plotter:
    """Create Bokeh visualizations for selected ideal functions and mapped test data."""

    def __init__(self, output_path: str):
        """Initialize the plotter with the output HTML file path."""
        self.output_path = Path(output_path)

    def create_plot(self, train_df, ideal_df, mapped_test_df, best_matches_df) -> None:
        """Generate and save an HTML plot of ideal functions and mapped test points."""
        output_file(self.output_path)

        plot = figure(
            title="Ideal Functions and Mapped Test Data",
            x_axis_label="x",
            y_axis_label="y",
            width=1000,
            height=600
        )

        colors = Category10[10]

        for index, row in best_matches_df.iterrows():
            ideal_col = row["ideal_function"]
            train_col = row["train_function"]
            color = colors[index]

            plot.line(
                ideal_df["x"],
                ideal_df[ideal_col],
                legend_label=ideal_col,
                line_width=2,
                color=color
            )

            plot.line(
                train_df["x"],
                train_df[train_col],
                legend_label=f"{train_col} (training)",
                line_width=2,
                line_dash="dashed",
                color=color,
                alpha=0.8
            )
            
    

        plot.scatter(
            mapped_test_df["x"],
            mapped_test_df["y"],
            size=6,
            color="black",
            alpha=0.6,
            legend_label="Mapped Test Points"
        )

        plot.legend.location = "top_left"
        plot.legend.click_policy = "hide"

        save(plot)