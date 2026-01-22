"""
Pytest configuration and shared fixtures for testing.
"""

import pytest
import pandas as pd
import numpy as np
from pathlib import Path
import sys
import matplotlib

# Force matplotlib to not use any Xwindow backend (Fixes the Tkinter error)
matplotlib.use('Agg')

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))


@pytest.fixture
def sample_data():
    """Create sample Titanic-like data for testing."""
    return pd.DataFrame({
        'PassengerId': range(1, 11),
        'Survived': [0, 1, 1, 0, 1, 0, 0, 1, 1, 0],
        'Pclass': [3, 1, 3, 1, 3, 3, 1, 3, 3, 2],
        'Name': [
            'Braund, Mr. Owen Harris',
            'Cumings, Mrs. John Bradley',
            'Heikkinen, Miss. Laina',
            'Futrelle, Mrs. Jacques Heath',
            'Allen, Mr. William Henry',
            'Moran, Mr. James',
            'McCarthy, Mr. Timothy J',
            'Palsson, Master. Gosta Leonard',
            'Johnson, Mrs. Oscar W',
            'Nasser, Mrs. Nicholas'
        ],
        'Sex': ['male', 'female', 'female', 'female', 'male', 'male', 'male', 'male', 'female', 'female'],
        'Age': [22.0, 38.0, 26.0, 35.0, 35.0, None, 54.0, 2.0, 27.0, 14.0],
        'SibSp': [1, 1, 0, 1, 0, 0, 0, 3, 0, 1],
        'Parch': [0, 0, 0, 0, 0, 0, 0, 1, 2, 0],
        'Ticket': ['A/5 21171', 'PC 17599', 'STON/O2. 3101282', '113803', '373450', '330877', '17463', '349909', '347742', '237736'],
        'Fare': [7.25, 71.2833, 7.925, 53.1, 8.05, 8.4583, 51.8625, 21.075, 11.1333, 30.0708],
        'Cabin': [None, 'C85', None, 'C123', None, None, 'E46', None, None, None],
        'Embarked': ['S', 'C', 'S', 'S', 'S', 'Q', 'S', 'S', 'S', 'C']
    })


@pytest.fixture
def sample_data_with_missing():
    """Create sample data with missing values for testing."""
    return pd.DataFrame({
        'Age': [25.0, None, 30.0, None, 35.0],
        'Fare': [10.5, 20.0, None, 15.5, 25.0],
        'Embarked': ['S', None, 'C', 'Q', None],
        'Sex': ['male', 'female', 'male', 'female', 'male'],
        'Survived': [0, 1, 1, 0, 1]
    })


@pytest.fixture
def numeric_features():
    """List of numeric feature names."""
    return ["Age", "Fare"]


@pytest.fixture
def categorical_features():
    """List of categorical feature names."""
    return ["Embarked", "Sex"]


@pytest.fixture
def training_data(sample_data):
    """
    Load training data for integration tests.
    We return the clean 'sample_data' instead of loading the corrupt CSV file.
    """
    return sample_data


@pytest.fixture
def simple_functions():
    """Simple functions for testing composition."""
    return {
        'add_one': lambda x: x + 1,
        'multiply_two': lambda x: x * 2,
        'square': lambda x: x ** 2,
        'subtract_three': lambda x: x - 3,
    }


@pytest.fixture
def sample_names():
    """Sample passenger names for testing title extraction."""
    return [
        "Braund, Mr. Owen Harris",
        "Cumings, Mrs. John Bradley (Florence Briggs Thayer)",
        "Heikkinen, Miss. Laina",
        "Futrelle, Mrs. Jacques Heath (Lily May Peel)",
        "Allen, Mr. William Henry",
        "Palsson, Master. Gosta Leonard",
        "Johnson, Mrs. Oscar W",
    ]


@pytest.fixture
def sample_cabins():
    """Sample cabin values for testing."""
    return ["C85", None, "E46", "", "C123", np.nan, "A23"]


@pytest.fixture
def sample_family_data():
    """Sample family data (SibSp, Parch) for testing."""
    return [
        (1, 0),  # 1 sibling, 0 parents
        (0, 2),  # 0 siblings, 2 parents
        (0, 0),  # Alone
        (1, 2),  # 1 sibling, 2 parents
        (0, 1),  # 0 siblings, 1 parent
        (3, 0),  # 3 siblings, 0 parents
    ]
