import sys
from pathlib import Path

import pandas as pd

sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))

from data_loader import DataLoader
from matcher import FunctionMatcher


def test_calculate_sse_returns_float():
    loader = DataLoader(
        train_path="data/train.csv",
        ideal_path="data/ideal.csv",
        test_path="data/test.csv"
    )

    train_df = loader.load_train_data()
    ideal_df = loader.load_ideal_data()

    matcher = FunctionMatcher(train_df, ideal_df)
    sse = matcher.calculate_sse("y1", "y1")

    assert isinstance(sse, float)
    assert sse >= 0
    
def test_find_best_matches_returns_dictionary_with_four_train_columns():
    loader = DataLoader(
        train_path="data/train.csv",
        ideal_path="data/ideal.csv",
        test_path="data/test.csv"
    )

    train_df = loader.load_train_data()
    ideal_df = loader.load_ideal_data()

    matcher = FunctionMatcher(train_df, ideal_df)
    best_matches = matcher.find_best_matches()

    assert isinstance(best_matches, dict)
    assert len(best_matches) == 4
    assert "y1" in best_matches
    assert "y2" in best_matches
    assert "y3" in best_matches
    assert "y4" in best_matches

def test_calculate_max_deviation_returns_float():
    loader = DataLoader(
        train_path="data/train.csv",
        ideal_path="data/ideal.csv",
        test_path="data/test.csv"
    )

    train_df = loader.load_train_data()
    ideal_df = loader.load_ideal_data()

    matcher = FunctionMatcher(train_df, ideal_df)
    max_dev = matcher.calculate_max_deviation("y1", "y13")

    assert isinstance(max_dev, float)
    assert max_dev >= 0

def test_get_best_matches_with_deviation_contains_max_deviation():
    loader = DataLoader(
        train_path="data/train.csv",
        ideal_path="data/ideal.csv",
        test_path="data/test.csv"
    )

    train_df = loader.load_train_data()
    ideal_df = loader.load_ideal_data()

    matcher = FunctionMatcher(train_df, ideal_df)
    results = matcher.get_best_matches_with_deviation()

    assert "max_deviation" in results["y1"]
    assert "max_deviation" in results["y2"]
    assert "max_deviation" in results["y3"]
    assert "max_deviation" in results["y4"]

def test_map_test_data_returns_dataframe():
    loader = DataLoader(
        train_path="data/train.csv",
        ideal_path="data/ideal.csv",
        test_path="data/test.csv"
    )

    train_df = loader.load_train_data()
    ideal_df = loader.load_ideal_data()
    test_df = loader.load_test_data()

    matcher = FunctionMatcher(train_df, ideal_df)
    mapped_df = matcher.map_test_data(test_df)

    assert isinstance(mapped_df, pd.DataFrame)
    assert "x" in mapped_df.columns
    assert "y" in mapped_df.columns
    assert "ideal_function" in mapped_df.columns
    assert "deviation" in mapped_df.columns

def test_map_test_data_is_not_empty():
    loader = DataLoader(
        train_path="data/train.csv",
        ideal_path="data/ideal.csv",
        test_path="data/test.csv"
    )

    train_df = loader.load_train_data()
    ideal_df = loader.load_ideal_data()
    test_df = loader.load_test_data()

    matcher = FunctionMatcher(train_df, ideal_df)
    mapped_df = matcher.map_test_data(test_df)

    assert not mapped_df.empty