import os
from src.data_loader import load_data
from src.experiments import experiment_with_leakage, experiment_without_leakage

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(base_dir, "src", "timeseries_data_leakage_demo.csv")

    df = load_data(file_path)

    print("Running Experiment WITH Leakage...")
    experiment_with_leakage(df)

    print("\nRunning Experiment WITHOUT Leakage...")
    experiment_without_leakage(df)


if __name__ == "__main__":
    main()