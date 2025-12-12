"""
Data Loading Utilities

Functions for loading and initial processing of datasets.
"""

import pandas as pd
import numpy as np
from typing import Optional, Tuple
import warnings

warnings.filterwarnings('ignore')


def load_airbnb_data(filepath: Optional[str] = None, sample_size: Optional[int] = None) -> pd.DataFrame:
    """
    Load Airbnb NYC dataset from CSV file.
    
    Parameters:
    -----------
    filepath : str, optional
        Path to the CSV file. If None, will try default locations.
    sample_size : int, optional
        Number of random samples to return (for testing)
    
    Returns:
    --------
    pd.DataFrame
        Loaded dataset
    """
    from pathlib import Path
    
    # Default file paths to try
    if filepath is None:
        base_paths = [
            Path(__file__).parent.parent / 'data' / 'raw' / 'AB_NYC_2019.csv',
            Path('data/raw/AB_NYC_2019.csv'),
            Path('AB_NYC_2019.csv'),
        ]
        for path in base_paths:
            if path.exists():
                filepath = str(path)
                break
    
    if filepath is None:
        print("📦 No dataset found. Creating sample data for demonstration...")
        return create_sample_airbnb_data()
    
    try:
        df = pd.read_csv(filepath)
        print(f"✅ Loaded {len(df):,} records from {filepath}")
        
        if sample_size and sample_size < len(df):
            df = df.sample(n=sample_size, random_state=42)
            print(f"📊 Sampled {sample_size:,} records")
        
        return df
    
    except FileNotFoundError:
        print(f"❌ Error: File not found at {filepath}")
        print("Creating sample dataset for demonstration...")
        return create_sample_airbnb_data()


def load_taxi_data(filepath: str, sample_size: Optional[int] = None) -> pd.DataFrame:
    """
    Load NYC Taxi dataset from CSV or Parquet file.
    
    Parameters:
    -----------
    filepath : str
        Path to the data file
    sample_size : int, optional
        Number of random samples to return
    
    Returns:
    --------
    pd.DataFrame
        Loaded dataset
    """
    try:
        if filepath.endswith('.parquet'):
            df = pd.read_parquet(filepath)
        elif filepath.endswith('.csv'):
            df = pd.read_csv(filepath)
        else:
            raise ValueError("File must be .csv or .parquet format")
        
        print(f"✅ Loaded {len(df):,} records from {filepath}")
        
        if sample_size and sample_size < len(df):
            df = df.sample(n=sample_size, random_state=42)
            print(f"📊 Sampled {sample_size:,} records")
        
        return df
    
    except FileNotFoundError:
        print(f"❌ Error: File not found at {filepath}")
        return None


def create_sample_airbnb_data(n_samples: int = 5000) -> pd.DataFrame:
    """
    Create sample Airbnb dataset for demonstration purposes.
    
    Parameters:
    -----------
    n_samples : int
        Number of samples to generate
    
    Returns:
    --------
    pd.DataFrame
        Sample dataset
    """
    np.random.seed(42)
    
    df = pd.DataFrame({
        'id': range(1, n_samples + 1),
        'name': [f'Listing_{i}' for i in range(1, n_samples + 1)],
        'host_id': np.random.randint(1, 1000, n_samples),
        'host_name': [f'Host_{i}' for i in np.random.randint(1, 1000, n_samples)],
        'neighbourhood_group': np.random.choice(
            ['Manhattan', 'Brooklyn', 'Queens', 'Bronx', 'Staten Island'], 
            n_samples, 
            p=[0.44, 0.30, 0.16, 0.07, 0.03]
        ),
        'neighbourhood': [f'Neighborhood_{i}' for i in np.random.randint(1, 50, n_samples)],
        'latitude': np.random.uniform(40.5, 40.9, n_samples),
        'longitude': np.random.uniform(-74.3, -73.7, n_samples),
        'room_type': np.random.choice(
            ['Entire home/apt', 'Private room', 'Shared room'], 
            n_samples, 
            p=[0.52, 0.45, 0.03]
        ),
        'price': np.random.lognormal(4.5, 0.8, n_samples).astype(int),
        'minimum_nights': np.random.choice([1, 2, 3, 5, 7, 30], n_samples, 
                                          p=[0.4, 0.2, 0.15, 0.1, 0.1, 0.05]),
        'number_of_reviews': np.random.poisson(20, n_samples),
        'last_review': pd.date_range('2019-01-01', '2019-12-31', periods=n_samples),
        'reviews_per_month': np.random.uniform(0, 5, n_samples),
        'calculated_host_listings_count': np.random.choice([1, 2, 3, 5, 10], n_samples, 
                                                           p=[0.6, 0.2, 0.1, 0.05, 0.05]),
        'availability_365': np.random.randint(0, 366, n_samples)
    })
    
    print(f"✅ Created sample dataset with {n_samples:,} records")
    return df


def load_multiple_datasets(airbnb_path: str, taxi_path: Optional[str] = None) -> Tuple[pd.DataFrame, Optional[pd.DataFrame]]:
    """
    Load multiple datasets at once.
    
    Parameters:
    -----------
    airbnb_path : str
        Path to Airbnb dataset
    taxi_path : str, optional
        Path to Taxi dataset
    
    Returns:
    --------
    Tuple[pd.DataFrame, Optional[pd.DataFrame]]
        Tuple of (airbnb_df, taxi_df)
    """
    airbnb_df = load_airbnb_data(airbnb_path)
    taxi_df = None
    
    if taxi_path:
        taxi_df = load_taxi_data(taxi_path)
    
    return airbnb_df, taxi_df


if __name__ == "__main__":
    # Test the functions
    print("Testing data_loader module...")
    sample_df = create_sample_airbnb_data(100)
    print(f"\nSample data shape: {sample_df.shape}")
    print(f"Columns: {list(sample_df.columns)}")
