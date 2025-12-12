"""
General Utility Functions

Helper functions for common tasks.
"""

import os
import json
import pickle
from pathlib import Path
from typing import Any, Dict, Optional
import pandas as pd
import matplotlib.pyplot as plt


def create_output_dir(dir_path: str) -> None:
    """
    Create output directory if it doesn't exist.
    
    Parameters:
    -----------
    dir_path : str
        Directory path to create
    """
    Path(dir_path).mkdir(parents=True, exist_ok=True)
    print(f"✅ Directory created/verified: {dir_path}")


def save_figure(fig: plt.Figure, filepath: str, dpi: int = 300, **kwargs) -> None:
    """
    Save matplotlib figure with standard settings.
    
    Parameters:
    -----------
    fig : plt.Figure
        Matplotlib figure object
    filepath : str
        Output file path
    dpi : int
        Resolution in dots per inch
    **kwargs : dict
        Additional arguments for savefig
    """
    # Ensure directory exists
    output_dir = os.path.dirname(filepath)
    if output_dir:
        create_output_dir(output_dir)
    
    fig.savefig(filepath, dpi=dpi, bbox_inches='tight', **kwargs)
    print(f"💾 Figure saved: {filepath}")


def save_dataframe(df: pd.DataFrame, filepath: str, file_format: str = 'csv') -> None:
    """
    Save dataframe to file in specified format.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Dataframe to save
    filepath : str
        Output file path
    file_format : str
        Format: 'csv', 'parquet', 'excel', or 'json'
    """
    # Ensure directory exists
    output_dir = os.path.dirname(filepath)
    if output_dir:
        create_output_dir(output_dir)
    
    if file_format == 'csv':
        df.to_csv(filepath, index=False)
    elif file_format == 'parquet':
        df.to_parquet(filepath, index=False)
    elif file_format == 'excel':
        df.to_excel(filepath, index=False)
    elif file_format == 'json':
        df.to_json(filepath, orient='records', indent=2)
    else:
        raise ValueError(f"Unsupported format: {file_format}")
    
    print(f"💾 Dataframe saved: {filepath}")


def save_dict_to_json(data: Dict, filepath: str) -> None:
    """
    Save dictionary to JSON file.
    
    Parameters:
    -----------
    data : Dict
        Dictionary to save
    filepath : str
        Output file path
    """
    output_dir = os.path.dirname(filepath)
    if output_dir:
        create_output_dir(output_dir)
    
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)
    
    print(f"💾 JSON saved: {filepath}")


def load_dict_from_json(filepath: str) -> Dict:
    """
    Load dictionary from JSON file.
    
    Parameters:
    -----------
    filepath : str
        Input file path
    
    Returns:
    --------
    Dict
        Loaded dictionary
    """
    with open(filepath, 'r') as f:
        data = json.load(f)
    
    print(f"📂 JSON loaded: {filepath}")
    return data


def save_model(model: Any, filepath: str) -> None:
    """
    Save machine learning model using pickle.
    
    Parameters:
    -----------
    model : Any
        Model object to save
    filepath : str
        Output file path
    """
    output_dir = os.path.dirname(filepath)
    if output_dir:
        create_output_dir(output_dir)
    
    with open(filepath, 'wb') as f:
        pickle.dump(model, f)
    
    print(f"💾 Model saved: {filepath}")


def load_model(filepath: str) -> Any:
    """
    Load machine learning model from pickle file.
    
    Parameters:
    -----------
    filepath : str
        Input file path
    
    Returns:
    --------
    Any
        Loaded model object
    """
    with open(filepath, 'rb') as f:
        model = pickle.load(f)
    
    print(f"📂 Model loaded: {filepath}")
    return model


def print_section_header(title: str, width: int = 80, char: str = "=") -> None:
    """
    Print a formatted section header.
    
    Parameters:
    -----------
    title : str
        Section title
    width : int
        Total width of header
    char : str
        Character to use for border
    """
    print("\n" + char * width)
    print(f" {title} ".center(width, char))
    print(char * width + "\n")


def get_summary_stats(df: pd.DataFrame, column: str) -> Dict[str, float]:
    """
    Get comprehensive summary statistics for a column.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Input dataframe
    column : str
        Column name
    
    Returns:
    --------
    Dict[str, float]
        Dictionary of statistics
    """
    return {
        'count': df[column].count(),
        'mean': df[column].mean(),
        'median': df[column].median(),
        'std': df[column].std(),
        'min': df[column].min(),
        'max': df[column].max(),
        'q25': df[column].quantile(0.25),
        'q75': df[column].quantile(0.75),
        'skew': df[column].skew(),
        'kurtosis': df[column].kurtosis()
    }


def format_large_number(num: float) -> str:
    """
    Format large numbers with K, M, B suffixes.
    
    Parameters:
    -----------
    num : float
        Number to format
    
    Returns:
    --------
    str
        Formatted string
    """
    if abs(num) >= 1e9:
        return f"{num/1e9:.1f}B"
    elif abs(num) >= 1e6:
        return f"{num/1e6:.1f}M"
    elif abs(num) >= 1e3:
        return f"{num/1e3:.1f}K"
    else:
        return f"{num:.1f}"


def create_project_report(df: pd.DataFrame, output_path: str) -> None:
    """
    Create a comprehensive project report.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Dataframe to analyze
    output_path : str
        Path to save report
    """
    report = {
        'dataset_info': {
            'rows': len(df),
            'columns': len(df.columns),
            'memory_usage_mb': df.memory_usage(deep=True).sum() / 1024**2
        },
        'column_types': df.dtypes.astype(str).to_dict(),
        'missing_values': df.isnull().sum().to_dict(),
        'numerical_summary': df.describe().to_dict()
    }
    
    save_dict_to_json(report, output_path)
    print(f"📊 Project report created: {output_path}")


if __name__ == "__main__":
    print("Testing utils module...")
    print_section_header("TEST SECTION")
    print(f"Formatted number: {format_large_number(1234567)}")
