"""
Visualization Utilities

Reusable functions for creating professional visualizations.
"""

import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from typing import Optional, Tuple, List


def plot_price_distribution(df: pd.DataFrame, save_path: Optional[str] = None) -> None:
    """
    Create comprehensive price distribution visualizations.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Dataframe with 'price' column
    save_path : str, optional
        Path to save figure
    """
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle('📊 Price Distribution Analysis', fontsize=20, fontweight='bold')
    
    # Histogram with KDE
    sns.histplot(data=df, x='price', bins=50, kde=True, ax=axes[0, 0], color='#3498db')
    axes[0, 0].set_title('Distribution with KDE', fontsize=14, fontweight='bold')
    axes[0, 0].axvline(df['price'].median(), color='red', linestyle='--', label=f'Median: ${df["price"].median():.0f}')
    axes[0, 0].legend()
    
    # Box plot
    sns.boxplot(y=df['price'], ax=axes[0, 1], color='#e74c3c')
    axes[0, 1].set_title('Box Plot', fontsize=14, fontweight='bold')
    
    # Log scale
    sns.histplot(data=df, x='price', bins=50, ax=axes[1, 0], color='#2ecc71', log_scale=True)
    axes[1, 0].set_title('Log Scale Distribution', fontsize=14, fontweight='bold')
    
    # Statistics
    axes[1, 1].axis('off')
    stats_text = f"""
    STATISTICS
    
    Mean:     ${df['price'].mean():.2f}
    Median:   ${df['price'].median():.2f}
    Std Dev:  ${df['price'].std():.2f}
    Min:      ${df['price'].min():.2f}
    Max:      ${df['price'].max():.2f}
    """
    axes[1, 1].text(0.1, 0.5, stats_text, fontsize=14, family='monospace',
                   verticalalignment='center', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.show()


def plot_geographic_map(df: pd.DataFrame, color_column: str = 'price', 
                       save_path: Optional[str] = None) -> go.Figure:
    """
    Create interactive geographic map using Plotly.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Dataframe with latitude and longitude columns
    color_column : str
        Column to use for color coding
    save_path : str, optional
        Path to save HTML figure
    
    Returns:
    --------
    go.Figure
        Plotly figure object
    """
    fig = px.scatter_mapbox(
        df.sample(min(2000, len(df))),
        lat='latitude',
        lon='longitude',
        color=color_column,
        size=color_column if pd.api.types.is_numeric_dtype(df[color_column]) else None,
        hover_data=['neighbourhood_group', 'room_type', 'price'] if all(c in df.columns for c in ['neighbourhood_group', 'room_type', 'price']) else None,
        color_continuous_scale='Viridis',
        size_max=15,
        zoom=10,
        title='🗺️ Geographic Distribution Map',
        height=600
    )
    
    fig.update_layout(
        mapbox_style='open-street-map',
        mapbox=dict(center=dict(lat=40.7128, lon=-74.0060))
    )
    
    if save_path:
        fig.write_html(save_path)
    
    return fig


def plot_correlation_heatmap(df: pd.DataFrame, columns: Optional[List[str]] = None,
                            save_path: Optional[str] = None) -> None:
    """
    Create correlation heatmap for numerical features.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Input dataframe
    columns : List[str], optional
        Specific columns to include
    save_path : str, optional
        Path to save figure
    """
    if columns is None:
        columns = df.select_dtypes(include=[np.number]).columns.tolist()
    
    correlation_matrix = df[columns].corr()
    
    fig, ax = plt.subplots(figsize=(12, 10))
    mask = np.triu(np.ones_like(correlation_matrix, dtype=bool))
    sns.heatmap(correlation_matrix, mask=mask, annot=True, fmt='.2f', cmap='coolwarm',
                center=0, square=True, linewidths=1, cbar_kws={"shrink": 0.8},
                vmin=-1, vmax=1, ax=ax)
    ax.set_title('🔥 Correlation Matrix', fontsize=16, fontweight='bold', pad=20)
    
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.show()


def plot_temporal_patterns(df: pd.DataFrame, date_column: str = 'last_review',
                          save_path: Optional[str] = None) -> None:
    """
    Create temporal pattern visualizations.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Dataframe with date column
    date_column : str
        Name of date column
    save_path : str, optional
        Path to save figure
    """
    if date_column not in df.columns or df[date_column].isna().all():
        print("⚠️ No valid date data available")
        return
    
    df_temp = df.copy()
    df_temp[date_column] = pd.to_datetime(df_temp[date_column])
    df_temp['year_month'] = df_temp[date_column].dt.to_period('M')
    df_temp['month'] = df_temp[date_column].dt.month
    
    fig, axes = plt.subplots(2, 1, figsize=(16, 10))
    fig.suptitle('📅 Temporal Patterns Analysis', fontsize=20, fontweight='bold')
    
    # Monthly trend
    monthly_counts = df_temp.groupby('year_month').size()
    axes[0].plot(monthly_counts.index.astype(str), monthly_counts.values, 
                marker='o', linewidth=2, color='#3498db')
    axes[0].set_title('Monthly Trend', fontsize=14, fontweight='bold')
    axes[0].set_xlabel('Month')
    axes[0].set_ylabel('Count')
    axes[0].tick_params(axis='x', rotation=45)
    axes[0].grid(alpha=0.3)
    
    # Seasonal pattern
    month_names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                   'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    monthly_dist = df_temp['month'].value_counts().sort_index()
    axes[1].bar(range(1, 13), [monthly_dist.get(i, 0) for i in range(1, 13)], 
                color='#2ecc71', alpha=0.7)
    axes[1].set_xticks(range(1, 13))
    axes[1].set_xticklabels(month_names)
    axes[1].set_title('Seasonal Pattern', fontsize=14, fontweight='bold')
    axes[1].set_xlabel('Month')
    axes[1].set_ylabel('Count')
    axes[1].grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.show()


def create_dashboard_plot(df: pd.DataFrame, metrics: List[str]) -> go.Figure:
    """
    Create interactive dashboard with multiple metrics.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Input dataframe
    metrics : List[str]
        List of metric columns to visualize
    
    Returns:
    --------
    go.Figure
        Plotly figure with subplots
    """
    from plotly.subplots import make_subplots
    
    n_metrics = len(metrics)
    fig = make_subplots(rows=(n_metrics + 1) // 2, cols=2,
                        subplot_titles=metrics)
    
    for idx, metric in enumerate(metrics):
        row = (idx // 2) + 1
        col = (idx % 2) + 1
        
        fig.add_trace(
            go.Histogram(x=df[metric], name=metric),
            row=row, col=col
        )
    
    fig.update_layout(height=300 * ((n_metrics + 1) // 2), showlegend=False,
                     title_text="📊 Multi-Metric Dashboard")
    
    return fig


if __name__ == "__main__":
    print("Testing visualizations module...")
