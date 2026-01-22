"""Visualization utilities for the Titanic project."""

import matplotlib.pyplot as plt
import seaborn as sns


def plot_pclass_analysis(data, survived_col="Survived", pclass_col="Pclass", save_path=None):
    """
    Plot passenger class frequency and survival analysis.
    
    Args:
        data: DataFrame with passenger data
        survived_col: Name of the survival column
        pclass_col: Name of the passenger class column
        save_path: Optional path to save the figure
    """
    fig, axes = plt.subplots(1, 2, figsize=(12, 6))
    sns.countplot(data=data, x=pclass_col, ax=axes[0]).set_title("Frequency of Pclass")
    sns.barplot(data=data, x=pclass_col, y=survived_col, ax=axes[1]).set_title("Survival by Pclass")
    plt.tight_layout()
    
    if save_path:
        fig.savefig(save_path, dpi=300, bbox_inches='tight')
    else:
        plt.show()
    
    return fig


def plot_age_distribution(data, age_col="Age", bins=15, save_path=None):
    """
    Plot age distribution histogram.
    
    Args:
        data: DataFrame with passenger data
        age_col: Name of the age column
        bins: Number of bins for the histogram
        save_path: Optional path to save the figure
    """
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.histplot(data=data, x=age_col, bins=bins, kde=False, ax=ax).set_title("Age Distribution")
    plt.tight_layout()
    
    if save_path:
        fig.savefig(save_path, dpi=300, bbox_inches='tight')
    else:
        plt.show()
    
    return fig

