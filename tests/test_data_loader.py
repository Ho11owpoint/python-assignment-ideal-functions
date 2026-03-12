import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))

from data_loader import DataLoader
from exceptions import DataFileError


def test_load_train_data_returns_dataframe():
    loader = DataLoader(
        train_path="data/train.csv",
        ideal_path="data/ideal.csv",
        test_path="data/test.csv"
    )

    train_df = loader.load_train_data()

    assert isinstance(train_df, pd.DataFrame)
    assert not train_df.empty
    assert "x" in train_df.columns


def test_missing_file_raises_exception():
    loader = DataLoader(
        train_path="data/does_not_exist.csv",
        ideal_path="data/ideal.csv",
        test_path="data/test.csv"
    )

    with pytest.raises(DataFileError):
        loader.load_train_data()

def test_data_loader_inherits_from_base_loader():
    from base_loader import BaseLoader

    loader = DataLoader(
        train_path="data/train.csv",
        ideal_path="data/ideal.csv",
        test_path="data/test.csv"
    )

    assert isinstance(loader, BaseLoader)