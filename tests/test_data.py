"""Tests for data loading functions."""

import pytest
import pandas as pd
import os
from pathlib import Path
import sys

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from titanic_project.data.load_data import load_training_data, load_test_data


@pytest.fixture
def mock_data_dir(tmp_path):
    """
    Creates a temporary directory with clean 'train.csv' and 'test.csv' 
    files to use for testing only.
    """
    # 1. Create dummy training data
    train_df = pd.DataFrame({
        "PassengerId": [1, 2, 3],
        "Survived": [0, 1, 1],
        "Pclass": [3, 1, 3],
        "Name": ["Braund, Mr. Owen Harris", "Cumings, Mrs. John Bradley", "Heikkinen, Miss. Laina"],
        "Sex": ["male", "female", "female"],
        "Age": [22.0, 38.0, 26.0],
        "SibSp": [1, 1, 0],
        "Parch": [0, 0, 0],
        "Ticket": ["A/5 21171", "PC 17599", "STON/O2. 3101282"],
        "Fare": [7.25, 71.28, 7.92],
        "Cabin": [None, "C85", None],
        "Embarked": ["S", "C", "S"]
    })
    
    # 2. Create dummy test data (missing 'Survived')
    test_df = train_df.drop("Survived", axis=1)

    # 3. Save them to the temporary directory
    train_df.to_csv(tmp_path / "train.csv", index=False)
    test_df.to_csv(tmp_path / "test.csv", index=False)

    # 4. Return the path to this temp directory (as a string)
    return str(tmp_path)


@pytest.mark.unit
class TestDataLoading:
    """Tests for data loading functions."""
    
    def test_load_training_data(self, mock_data_dir):
        """Test that training data loads correctly."""
        # Use the mock_data_dir instead of "data/raw"
        data = load_training_data(data_dir=mock_data_dir)
        
        assert isinstance(data, pd.DataFrame)
        assert len(data) == 3  # We created 3 rows
        assert "Survived" in data.columns
    
    def test_load_test_data(self, mock_data_dir):
        """Test that test data loads correctly."""
        data = load_test_data(data_dir=mock_data_dir)
        
        assert isinstance(data, pd.DataFrame)
        assert len(data) == 3
    
    def test_training_data_columns(self, mock_data_dir):
        """Test that training data has expected columns."""
        data = load_training_data(data_dir=mock_data_dir)
        
        expected_columns = [
            "PassengerId", "Survived", "Pclass", "Name", "Sex", "Age",
            "SibSp", "Parch", "Ticket", "Fare", "Cabin", "Embarked"
        ]
        
        for col in expected_columns:
            assert col in data.columns, f"Missing column: {col}"
    
    def test_training_data_types(self, mock_data_dir):
        """Test that training data has correct data types."""
        data = load_training_data(data_dir=mock_data_dir)
        
        assert pd.api.types.is_integer_dtype(data["PassengerId"])
        assert pd.api.types.is_integer_dtype(data["Survived"])
        assert pd.api.types.is_object_dtype(data["Name"])
    
    def test_training_data_no_duplicate_ids(self, mock_data_dir):
        """Test that PassengerId values are unique."""
        data = load_training_data(data_dir=mock_data_dir)
        
        assert data["PassengerId"].is_unique
    
    def test_training_data_survived_values(self, mock_data_dir):
        """Test that Survived column contains only 0 and 1."""
        data = load_training_data(data_dir=mock_data_dir)
        
        unique_values = data["Survived"].dropna().unique()
        assert all(val in [0, 1] for val in unique_values)
    
    @pytest.mark.parametrize("column", [
        "PassengerId",
        "Survived",
        "Pclass",
        "Name",
        "Sex",
    ])
    def test_required_columns_exist(self, column, mock_data_dir):
        """Test that required columns exist (parametrized)."""
        data = load_training_data(data_dir=mock_data_dir)
        assert column in data.columns