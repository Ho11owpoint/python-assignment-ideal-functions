import math
import pandas as pd


class FunctionMatcher:
    """Match training functions to ideal functions and map eligible test data."""

    def __init__(self, train_df: pd.DataFrame, ideal_df: pd.DataFrame):
        """Initialize the matcher with training and ideal datasets."""
        self.train_df = train_df
        self.ideal_df = ideal_df

    def calculate_sse(self, train_col: str, ideal_col: str) -> float:
        """Calculate the sum of squared errors between one training and one ideal function."""
        diff = self.train_df[train_col] - self.ideal_df[ideal_col]
        sse = (diff ** 2).sum()
        return float(sse)

    def find_best_matches(self) -> dict:
        """Find the ideal function with the lowest SSE for each training function."""
        best_matches = {}

        train_columns = [col for col in self.train_df.columns if col != "x"]
        ideal_columns = [col for col in self.ideal_df.columns if col != "x"]

        for train_col in train_columns:
            best_ideal_col = None
            lowest_sse = float("inf")

            for ideal_col in ideal_columns:
                current_sse = self.calculate_sse(train_col, ideal_col)

                if current_sse < lowest_sse:
                    lowest_sse = current_sse
                    best_ideal_col = ideal_col

            best_matches[train_col] = {
                "ideal_column": best_ideal_col,
                "sse": lowest_sse
            }

        return best_matches

    def calculate_max_deviation(self, train_col: str, ideal_col: str) -> float:
        """Calculate the maximum absolute deviation between a training and matched ideal function."""
        diff = (self.train_df[train_col] - self.ideal_df[ideal_col]).abs()
        max_deviation = diff.max()
        return float(max_deviation)

    def get_best_matches_with_deviation(self) -> dict:
        """Return best matches together with their maximum deviations."""
        best_matches = self.find_best_matches()

        for train_col, result in best_matches.items():
            ideal_col = result["ideal_column"]
            max_dev = self.calculate_max_deviation(train_col, ideal_col)
            result["max_deviation"] = max_dev

        return best_matches

    def map_test_data(self, test_df: pd.DataFrame) -> pd.DataFrame:
        """Map test points to selected ideal functions using the allowed deviation rule."""
        best_matches = self.get_best_matches_with_deviation()
        mapped_rows = []

        for _, test_row in test_df.iterrows():
            test_x = test_row["x"]
            test_y = test_row["y"]

            best_fit = None
            smallest_deviation = float("inf")

            for _, result in best_matches.items():
                ideal_col = result["ideal_column"]
                max_deviation = result["max_deviation"]
                allowed_deviation = max_deviation * math.sqrt(2)

                ideal_row = self.ideal_df[self.ideal_df["x"] == test_x]

                if ideal_row.empty:
                    continue

                ideal_y = ideal_row.iloc[0][ideal_col]
                current_deviation = abs(test_y - ideal_y)

                if current_deviation <= allowed_deviation:
                    if current_deviation < smallest_deviation:
                        smallest_deviation = current_deviation
                        best_fit = {
                            "x": test_x,
                            "y": test_y,
                            "ideal_function": ideal_col,
                            "deviation": float(current_deviation)
                        }

            if best_fit is not None:
                mapped_rows.append(best_fit)

        return pd.DataFrame(mapped_rows)

    def get_best_matches_dataframe(self) -> pd.DataFrame:
        """Convert best match results into a pandas DataFrame for database storage."""
        best_matches = self.get_best_matches_with_deviation()

        rows = []
        for train_col, result in best_matches.items():
            rows.append({
                "train_function": train_col,
                "ideal_function": result["ideal_column"],
                "sse": result["sse"],
                "max_deviation": result["max_deviation"]
            })

        return pd.DataFrame(rows)