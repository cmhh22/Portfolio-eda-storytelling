"""
Data Preprocessing Utilities

Functions for cleaning and preprocessing datasets.
"""

import pandas as pd
import numpy as np
from typing import List, Optional, Union


def clean_data(df: pd.DataFrame, price_min: int = 10, price_max: int = 1000) -> pd.DataFrame:
    """
    Clean the dataset by handling missing values and outliers.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Input dataframe
    price_min : int
        Minimum acceptable price
    price_max : int
        Maximum acceptable price
    
    Returns:
    --------
    pd.DataFrame
        Cleaned dataframe
    """
    df_clean = df.copy()
    initial_rows = len(df_clean)
    
    # Remove duplicates
    df_clean = df_clean.drop_duplicates()
    print(f"🗑️ Removed {initial_rows - len(df_clean)} duplicate rows")
    
    # Handle missing values
    if 'name' in df_clean.columns:
        df_clean['name'].fillna('No Name', inplace=True)
    if 'host_name' in df_clean.columns:
        df_clean['host_name'].fillna('Unknown Host', inplace=True)
    if 'last_review' in df_clean.columns:
        df_clean['last_review'] = pd.to_datetime(df_clean['last_review'], errors='coerce')
    if 'reviews_per_month' in df_clean.columns:
        df_clean['reviews_per_month'].fillna(0, inplace=True)
    
    # Remove price outliers
    if 'price' in df_clean.columns:
        pre_filter = len(df_clean)
        df_clean = df_clean[(df_clean['price'] >= price_min) & (df_clean['price'] <= price_max)]
        print(f"🗑️ Removed {pre_filter - len(df_clean)} extreme price outliers")
    
    print(f"✅ Cleaning complete: {len(df_clean):,} rows remaining")
    return df_clean


def create_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Create derived features for analysis.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Input dataframe
    
    Returns:
    --------
    pd.DataFrame
        Dataframe with new features
    """
    df_feat = df.copy()
    
    # Temporal features
    if 'last_review' in df_feat.columns and df_feat['last_review'].notna().any():
        df_feat['days_since_last_review'] = (pd.Timestamp.now() - df_feat['last_review']).dt.days
        df_feat['review_month'] = df_feat['last_review'].dt.month
        df_feat['review_year'] = df_feat['last_review'].dt.year
        df_feat['review_year_month'] = df_feat['last_review'].dt.to_period('M')
        print("✅ Created temporal features")
    
    # Price categories
    if 'price' in df_feat.columns:
        df_feat['price_category'] = pd.cut(
            df_feat['price'], 
            bins=[0, 50, 100, 200, 1000], 
            labels=['Budget', 'Mid-range', 'Premium', 'Luxury']
        )
        df_feat['price_per_minimum_night'] = df_feat['price'] / df_feat.get('minimum_nights', 1)
        print("✅ Created price features")
    
    # Availability features
    if 'availability_365' in df_feat.columns:
        df_feat['occupied_days'] = 365 - df_feat['availability_365']
        df_feat['occupancy_rate'] = df_feat['occupied_days'] / 365
        print("✅ Created availability features")
    
    # Revenue estimation
    if 'price' in df_feat.columns and 'availability_365' in df_feat.columns:
        df_feat['estimated_annual_revenue'] = df_feat['price'] * df_feat['occupied_days']
        print("✅ Created revenue features")
    
    # Host features
    if 'calculated_host_listings_count' in df_feat.columns:
        df_feat['is_professional_host'] = df_feat['calculated_host_listings_count'] > 1
        print("✅ Created host features")
    
    # Review features
    if 'number_of_reviews' in df_feat.columns:
        df_feat['review_category'] = pd.cut(
            df_feat['number_of_reviews'],
            bins=[-1, 0, 10, 50, 1000],
            labels=['No Reviews', 'Few Reviews', 'Moderate Reviews', 'Many Reviews']
        )
        print("✅ Created review features")
    
    print(f"✅ Feature engineering complete: {len(df_feat.columns)} total columns")
    return df_feat


def handle_outliers(df: pd.DataFrame, columns: Union[str, List[str]], method: str = 'iqr', 
                   threshold: float = 1.5) -> pd.DataFrame:
    """
    Handle outliers in specified columns.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Input dataframe
    columns : str or List[str]
        Column(s) to process. Can be a single column name or list of column names.
    method : str
        Method to use: 'iqr' or 'zscore'
    threshold : float
        Threshold for outlier detection
    
    Returns:
    --------
    pd.DataFrame
        Dataframe with outliers handled
    """
    df_out = df.copy()
    
    # Convert single column to list
    if isinstance(columns, str):
        columns = [columns]
    
    for col in columns:
        if col not in df_out.columns:
            continue
        
        if method == 'iqr':
            Q1 = df_out[col].quantile(0.25)
            Q3 = df_out[col].quantile(0.75)
            IQR = Q3 - Q1
            lower_bound = Q1 - threshold * IQR
            upper_bound = Q3 + threshold * IQR
            
            outliers = ((df_out[col] < lower_bound) | (df_out[col] > upper_bound)).sum()
            df_out = df_out[(df_out[col] >= lower_bound) & (df_out[col] <= upper_bound)]
            print(f"🗑️ Removed {outliers} outliers from {col} using IQR method")
        
        elif method == 'zscore':
            from scipy import stats
            z_scores = np.abs(stats.zscore(df_out[col].dropna()))
            outliers = (z_scores > threshold).sum()
            df_out = df_out[z_scores <= threshold]
            print(f"🗑️ Removed {outliers} outliers from {col} using Z-score method")
    
    return df_out


def encode_categorical(df: pd.DataFrame, columns: List[str], method: str = 'onehot') -> pd.DataFrame:
    """
    Encode categorical variables.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Input dataframe
    columns : List[str]
        Columns to encode
    method : str
        Encoding method: 'onehot' or 'label'
    
    Returns:
    --------
    pd.DataFrame
        Dataframe with encoded features
    """
    df_enc = df.copy()
    
    for col in columns:
        if col not in df_enc.columns:
            continue
        
        if method == 'onehot':
            dummies = pd.get_dummies(df_enc[col], prefix=col, drop_first=True)
            df_enc = pd.concat([df_enc, dummies], axis=1)
            print(f"✅ One-hot encoded {col}")
        
        elif method == 'label':
            df_enc[f'{col}_encoded'] = pd.Categorical(df_enc[col]).codes
            print(f"✅ Label encoded {col}")
    
    return df_enc


if __name__ == "__main__":
    print("Testing preprocessing module...")
