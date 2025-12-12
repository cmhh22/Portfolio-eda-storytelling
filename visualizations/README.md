# 📊 Visualizations

This directory contains all generated visualizations from the EDA analysis.

## 📁 Contents

Generated visualizations are saved here during notebook execution. All images are in PNG format (300 DPI) for high quality, and interactive plots are in HTML format.

### Static Images (PNG)

1. **price_distribution.png** - Comprehensive price distribution analysis
2. **geographic_heatmap.png** - Borough-level concentration and pricing
3. **room_type_detailed.png** - Room type analysis with multiple perspectives
4. **correlation_matrix.png** - Feature correlation heatmap
5. **temporal_patterns.png** - Time-based patterns and seasonality
6. **customer_segments.png** - K-means clustering visualization
7. **revenue_analysis.png** - Revenue and host performance metrics

### Interactive Visualizations (HTML)

1. **geographic_map.html** - Interactive Plotly map
2. **room_type_analysis.html** - Interactive room type dashboard
3. **correlation_interactive.html** - Interactive correlation matrix
4. **clusters_3d.html** - 3D cluster visualization

## 🎨 Visualization Standards

- **Resolution**: 300 DPI minimum for static images
- **Format**: PNG for static, HTML for interactive
- **Size**: Optimized for GitHub display (max 10MB)
- **Style**: Consistent color palette across all visualizations
- **Accessibility**: Clear labels, legends, and titles

## 📤 Usage

These visualizations are referenced in:
- Main README.md
- Project notebooks
- Documentation
- Presentations

## 🔄 Regenerating Visualizations

Run the main storytelling notebook to regenerate all visualizations:

```bash
jupyter notebook notebooks/04_storytelling.ipynb
```

Or use the visualization functions directly:

```python
from src.visualizations import plot_price_distribution
from src.data_loader import load_airbnb_data

df = load_airbnb_data('data/raw/AB_NYC_2019.csv')
plot_price_distribution(df, save_path='visualizations/price_dist.png')
```

## 📊 Color Palette

Standard colors used across visualizations:
- Primary: `#3498db` (Blue)
- Secondary: `#e74c3c` (Red)
- Accent: `#2ecc71` (Green)
- Warning: `#f39c12` (Orange)
- Info: `#9b59b6` (Purple)

---

**Note**: Visualization files are tracked in Git for portfolio showcase purposes. Large files (>5MB) may be excluded.
