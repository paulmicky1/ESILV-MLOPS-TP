"""
Predicting Survival of an Individual on the Titanic 🚢

This script trains a Random Forest model to predict Titanic passenger survival.
"""

import argparse
import os
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from dotenv import load_dotenv
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import train_test_split

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent / "src"))

from titanic_project.features.functional_pipeline import build_pipeline

# Load environment variables
load_dotenv()

# Configure matplotlib for inline plotting
plt.ion()


def main():
    """Main execution function."""
    # Parse command-line arguments
    parser = argparse.ArgumentParser(
        description="Train a Random Forest model to predict Titanic passenger survival"
    )
    parser.add_argument(
        "--n-trees",
        type=int,
        default=20,
        help="Number of trees in the Random Forest (default: 20)",
    )
    args = parser.parse_args()

    n_trees = args.n_trees

    # Check API token from environment
    api_token = os.environ.get("JETON_API", "")

    if api_token.startswith("$"):
        print("API token has been configured properly")
    else:
        print("API token has not been configured")

    # ============================================================================
    # Data Loading
    # ============================================================================
    print("Loading training data...")
    training_data = pd.read_csv("data/raw/train.csv")
    print(f"Loaded {len(training_data)} records")
    print(training_data.head())

    # ============================================================================
    # Data Exploration
    # ============================================================================
    print("\nData Exploration")
    print("Missing values:")
    print(training_data.isnull().sum())

    # ============================================================================
    # Feature Engineering and Preprocessing
    # Using Functional Programming Patterns
    # ============================================================================
    numeric_features = ["Age", "Fare"]
    categorical_features = ["Embarked", "Sex"]

    # Build pipeline using functional composition
    pipe = build_pipeline(
        numeric_features=numeric_features,
        categorical_features=categorical_features,
        n_estimators=n_trees,
    )
    print(f"\nPipeline created with {n_trees} trees (using functional composition)")
    print(pipe)

    # ============================================================================
    # Train-Test Split
    # ============================================================================
    y = training_data["Survived"]
    # pylint: disable=invalid-name
    # ruff: noqa: N806 (ML convention: X for features)
    X = training_data.drop("Survived", axis="columns")

    # ruff: noqa: N806 (ML convention: X_train, X_test for features)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.1, random_state=42)

    # ============================================================================
    # Model Training
    # ============================================================================
    print("\nTraining model...")
    pipe.fit(X_train, y_train)
    print("Model trained successfully!")

    # ============================================================================
    # Model Evaluation
    # ============================================================================
    print("\nModel Evaluation")
    test_score = pipe.score(X_test, y_test)
    train_score = pipe.score(X_train, y_train)

    print(f"{test_score:.1%} correct answers on the test data for validation")
    print(f"{train_score:.1%} correct answers on the training data")
    print(20 * "-")
    print("Confusion matrix")
    print(confusion_matrix(y_test, pipe.predict(X_test)))


if __name__ == "__main__":
    main()
