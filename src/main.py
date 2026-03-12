from data_loader import DataLoader
from exceptions import DataFileError
from matcher import FunctionMatcher
from database import DatabaseManager
from plotter import Plotter


def main():
    """Run the full assignment workflow from data loading to output generation."""
    loader = DataLoader(
        train_path="data/train.csv",
        ideal_path="data/ideal.csv",
        test_path="data/test.csv"
    )

    try:
        train_df = loader.load_train_data()
        ideal_df = loader.load_ideal_data()
        test_df = loader.load_test_data()

        matcher = FunctionMatcher(train_df, ideal_df)

        best_matches_df = matcher.get_best_matches_dataframe()
        mapped_test_df = matcher.map_test_data(test_df)

        print("Best matching ideal functions:")
        for _, row in best_matches_df.iterrows():
            print(f"{row['train_function']} -> {row['ideal_function']}")
        print()

        db_manager = DatabaseManager("output/assignment.db")
        db_manager.save_dataframe(train_df, "train_data")
        db_manager.save_dataframe(ideal_df, "ideal_data")
        db_manager.save_dataframe(test_df, "test_data")
        db_manager.save_dataframe(best_matches_df, "best_matches")
        db_manager.save_dataframe(mapped_test_df, "mapped_test_data")

        plotter = Plotter("output/ideal_functions_plot.html")
        plotter.create_plot(train_df, ideal_df, mapped_test_df, best_matches_df)

        print("Database created successfully: output/assignment.db")
        print("Plot created successfully: output/ideal_functions_plot.html")
        print(f"Best matches rows saved: {len(best_matches_df)}")
        print(f"Mapped test rows saved: {len(mapped_test_df)}")

    except DataFileError as exc:
        print(f"Data loading error: {exc}")


if __name__ == "__main__":
    main()