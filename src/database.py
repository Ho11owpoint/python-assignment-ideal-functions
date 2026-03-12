from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine


class DatabaseManager:
    """Manage SQLite database creation and table storage for assignment results."""

    def __init__(self, db_path: str):
        """Initialize the database manager with the target database path."""
        self.db_path = Path(db_path)
        self.engine = create_engine(f"sqlite:///{self.db_path}")

    def save_dataframe(self, df: pd.DataFrame, table_name: str) -> None:
        """Save a pandas DataFrame into a SQLite table."""
        df.to_sql(table_name, self.engine, if_exists="replace", index=False)