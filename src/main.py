"""Main script for the Titanic project."""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from titanic_project.data.load_data import load_training_data
from titanic_project.models.train_model import create_model, evaluate_model, split_data, train_model
from titanic_project.visualization.plot import plot_age_distribution, plot_pclass_analysis


def main():
    """Main execution function."""
    print("Predicting Survival of an Individual on the Titanic 🚢")
    print("=" * 60)

    # Load data
    print("\nLoading training data...")
    # ruff: noqa: N806 (ML convention: TrainingData for dataset)
    TrainingData = load_training_data()
    print(f"Loaded {len(TrainingData)} records")
    print(TrainingData.head())

    # Data exploration
    print("\n" + "=" * 60)
    print("Data Exploration")
    print("=" * 60)
    print("\nMissing values:")
    print(TrainingData.isnull().sum())

    # Visualization
    print("\n" + "=" * 60)
    print("Visualizations")
    print("=" * 60)

    # Create reports/figures directory if it doesn't exist
    Path("reports/figures").mkdir(parents=True, exist_ok=True)

    plot_pclass_analysis(TrainingData, save_path="reports/figures/pclass_analysis.png")
    plot_age_distribution(TrainingData, save_path="reports/figures/age_distribution.png")
    print("\nFigures saved to reports/figures/")

    # Create and train model
    print("\n" + "=" * 60)
    print("Model Training")
    print("=" * 60)

    y = TrainingData["Survived"]
    # ruff: noqa: N806 (ML convention: X for features)
    X = TrainingData.drop("Survived", axis="columns")

    # ruff: noqa: N806 (ML convention: X_train, X_test for features)
    X_train, X_test, y_train, y_test = split_data(X, y, test_size=0.1)

    pipe = create_model(n_estimators=20)
    print(f"\nPipeline created: {pipe}")

    pipe = train_model(pipe, X_train, y_train)
    print("\nModel trained successfully!")

    # Evaluate model
    print("\n" + "=" * 60)
    print("Model Evaluation")
    print("=" * 60)
    evaluate_model(pipe, X_test, y_test, X_train, y_train)


if __name__ == "__main__":
    main()
