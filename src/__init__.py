"""
EDA Storytelling Project - Main Package
"""

__version__ = "1.0.0"
__author__ = "Carlos M. Hdez"

from .data_loader import load_airbnb_data, load_taxi_data
from .preprocessing import clean_data, create_features, handle_outliers
from .visualizations import (
    plot_price_distribution,
    plot_geographic_map,
    plot_correlation_heatmap,
    plot_temporal_patterns
)
from .utils import save_figure, create_output_dir

__all__ = [
    'load_airbnb_data',
    'load_taxi_data',
    'clean_data',
    'create_features',
    'handle_outliers',
    'plot_price_distribution',
    'plot_geographic_map',
    'plot_correlation_heatmap',
    'plot_temporal_patterns',
    'save_figure',
    'create_output_dir'
]
