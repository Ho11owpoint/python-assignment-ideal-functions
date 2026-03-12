from pathlib import Path
import pandas as pd

from base_loader import BaseLoader


class DataLoader(BaseLoader):
    """Load training, ideal, and test datasets for the assignment."""

    def __init__(self, train_path: str, ideal_path: str, test_path: str):
        """Initialize the loader with file paths for all required datasets."""
        self.train_path = Path(train_path)
        self.ideal_path = Path(ideal_path)
        self.test_path = Path(test_path)

    def load_train_data(self) -> pd.DataFrame:
        """Load the training dataset from CSV."""
        return self._load_csv_file(self.train_path)

    def load_ideal_data(self) -> pd.DataFrame:
        """Load the ideal dataset from CSV."""
        return self._load_csv_file(self.ideal_path)

    def load_test_data(self) -> pd.DataFrame:
        """Load the test dataset from CSV."""
        return self._load_csv_file(self.test_path)