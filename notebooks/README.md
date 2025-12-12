# 📊 EDA Storytelling - Main Kaggle Notebook

This notebook contains the complete exploratory analysis of the Airbnb NYC dataset, 
with a focus on visual storytelling and insights extraction.

## 🎯 Objectives

1. Explore geographic and temporal patterns
2. Identify factors influencing prices and demand
3. Create impactful visualizations (5+)
4. Extract actionable insights
5. Tell a coherent story with the data

## 📊 Dataset

- **Airbnb NYC**: ~50K listings with prices, location, reviews

## 🔧 Libraries

```python
# Data manipulation
import pandas as pd
import numpy as np
from datetime import datetime

# Visualization
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
import folium
from folium.plugins import HeatMap

# Statistics
from scipy import stats
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA

# Settings
import warnings
warnings.filterwarnings('ignore')

plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")
%matplotlib inline
```

## 📝 Analysis Structure

### Part 1: Initial Exploration
- Data loading
- Dimension and type analysis
- Missing values identification
- Descriptive statistics

### Part 2: Cleaning and Preprocessing
- Outlier handling
- Missing value imputation
- Feature engineering
- Transformations

### Part 3: Univariate Analysis
- Numerical variable distributions
- Categorical variable frequencies
- Anomaly detection

### Part 4: Bivariate Analysis
- Correlations
- Key variable relationships
- Segmentation

### Part 5: Geographic Analysis
- Heatmaps
- Service concentration
- Premium vs economic zones

### Part 6: Temporal Analysis
- Hour-of-day patterns
- Weekly trends
- Monthly/annual seasonality

### Part 7: Advanced Visualizations
- Interactive plots
- Dashboards
- Visual storytelling

### Part 8: Insights and Conclusions
- Key findings
- Recommendations
- Next steps

## 📈 Expected Visualizations

1. **Geographic Heatmap**: Concentration of listings
2. **Price Distribution**: Histograms with statistics
3. **Temporal Analysis**: Time series and patterns
4. **Correlation Matrix**: Relationship heatmap
5. **Clustering**: Customer/zone segmentation
6. **Box Plots**: Comparison by categories
7. **Sunburst/Treemap**: Hierarchies and proportions

## 🎓 Applied Skills

- Pandas & NumPy for data manipulation
- Matplotlib, Seaborn, Plotly for visualization
- Folium for geographic maps
- Statistical analysis with Scipy
- Basic Machine Learning (clustering, PCA)
- Data storytelling
- Jupyter best practices

---

**Note**: This is a template. The complete executable notebook is at 
`notebooks/04_storytelling.ipynb`
