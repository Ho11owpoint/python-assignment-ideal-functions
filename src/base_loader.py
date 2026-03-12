from pathlib import Path
import pandas as pd

from exceptions import DataFileError


class BaseLoader:
    """Provide shared functionality for loading and validating CSV files."""

    def _load_csv_file(self, file_path: Path) -> pd.DataFrame:
        """Load a CSV file and validate that it exists and contains data."""
        if not file_path.exists():
            raise DataFileError(f"File not found: {file_path}")

        try:
            df = pd.read_csv(file_path)
        except Exception as exc:
            raise DataFileError(f"Could not read file: {file_path}") from exc

        if df.empty:
            raise DataFileError(f"File is empty: {file_path}")

        return df