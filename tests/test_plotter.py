import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))

from data_loader import DataLoader
from matcher import FunctionMatcher
from plotter import Plotter


def test_create_plot_generates_html_file(tmp_path):
    loader = DataLoader(
        train_path="data/train.csv",
        ideal_path="data/ideal.csv",
        test_path="data/test.csv"
    )

    train_df = loader.load_train_data()
    ideal_df = loader.load_ideal_data()
    test_df = loader.load_test_data()

    matcher = FunctionMatcher(train_df, ideal_df)
    best_matches_df = matcher.get_best_matches_dataframe()
    mapped_test_df = matcher.map_test_data(test_df)

    output_file = tmp_path / "test_plot.html"

    plotter = Plotter(str(output_file))
    plotter.create_plot(train_df, ideal_df, mapped_test_df, best_matches_df)

    assert output_file.exists()