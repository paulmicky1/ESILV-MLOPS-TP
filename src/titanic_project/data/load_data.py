"""Data loading utilities for the Titanic project."""

import pandas as pd
from pathlib import Path


def load_training_data(data_dir: str = "data/raw") -> pd.DataFrame:
    """
    Load the training data from CSV file.
    
    Args:
        data_dir: Directory containing the data files
        
    Returns:
        DataFrame containing the training data
    """
    data_path = Path(data_dir) / "train.csv"
    return pd.read_csv(data_path)


def load_test_data(data_dir: str = "data/raw") -> pd.DataFrame:
    """
    Load the test data from CSV file.
    
    Args:
        data_dir: Directory containing the data files
        
    Returns:
        DataFrame containing the test data
    """
    data_path = Path(data_dir) / "test.csv"
    return pd.read_csv(data_path)





