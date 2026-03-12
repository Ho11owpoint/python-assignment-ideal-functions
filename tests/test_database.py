import sys
from pathlib import Path

import pandas as pd

sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))

from database import DatabaseManager


def test_save_dataframe_creates_database_table(tmp_path):
    db_file = tmp_path / "test_assignment.db"
    db_manager = DatabaseManager(str(db_file))

    df = pd.DataFrame({
        "x": [1, 2],
        "y": [3, 4]
    })

    db_manager.save_dataframe(df, "sample_table")

    assert db_file.exists()