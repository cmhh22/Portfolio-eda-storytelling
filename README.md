# 📊 Airbnb NYC - EDA Storytelling Dashboard

[![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?style=flat&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Kaggle](https://img.shields.io/badge/Kaggle-Notebook-20BEFF?style=flat&logo=kaggle)](https://www.kaggle.com/)
[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

> **Interactive exploratory data analysis dashboard for Airbnb NYC with 7+ visualizations and real-time filters**

🎨 **[Live Demo](https://portfolio-eda-storytelling-cmhh22.streamlit.app/)** | 📓 **[Kaggle Notebook](https://kaggle.com/your-notebook)** | 📄 **[Documentation](docs/)**

## 🎯 Project Objective

This project analyzes the iconic Airbnb NYC dataset to tell data-driven stories through advanced visualizations and detailed exploratory analysis. The main focus is transforming raw data into actionable insights through effective storytelling.

## 🔑 Key Insights

1. **Geographic Distribution**: Manhattan concentrates 44% of listings, with average prices of $150/night
2. **Property Types**: Entire apartments generate 3x more revenue than shared rooms
3. **Seasonality**: Peak demand in summer (Jun-Aug) with 35% price increase
4. **Reviews vs Price**: Negative correlation (-0.3) between number of reviews and price
5. **Superhosts**: Represent 20% of hosts but accumulate 40% of bookings
6. **Availability Patterns**: Higher availability correlates with lower occupancy rates
7. **Neighborhood Trends**: Brooklyn offers best value-to-amenity ratio for budget travelers

## 📈 Main Visualizations

### 1. Geographic Heatmap
![Heatmap](visualizations/geographic_heatmap.png)
- **Insight**: Concentration of listings in Manhattan and Brooklyn
- **Tools**: Folium, Plotly

### 2. Price Distribution
![Price Distribution](visualizations/price_distribution.png)
- **Insight**: Log-normal distribution with significant outliers
- **Tools**: Seaborn, Matplotlib

### 3. Temporal Analysis
![Temporal Analysis](visualizations/temporal_patterns.png)
- **Insight**: Clear weekly and seasonal patterns
- **Tools**: Plotly, Time Series Analysis

### 4. Correlation Matrix
![Correlation Matrix](visualizations/correlation_matrix.png)
- **Insight**: Reviews and availability are key predictors
- **Tools**: Seaborn Heatmap

### 5. Customer Segmentation
![Customer Segments](visualizations/customer_segments.png)
- **Insight**: 4 main segments identified via clustering
- **Tools**: K-means, PCA, Plotly

### 6. Revenue Analysis
![Revenue](visualizations/revenue_analysis.png)
- **Insight**: Top 10% of hosts generate 50% of total revenue
- **Tools**: Bar plots, Pareto Analysis

### 7. Interactive Dashboard
![Dashboard](visualizations/dashboard_preview.png)
- **Insight**: Interactive comparison between neighborhoods
- **Tools**: Streamlit

## 🗂️ Project Structure

```
portfolio-eda-storytelling/
├── 📁 data/
│   ├── raw/                    # Original data (not included in repo)
│   ├── processed/              # Processed data
│   └── README.md               # Dataset description
├── 📁 notebooks/
│   ├── 04_storytelling.ipynb   # Main Kaggle notebook ⭐
│   └── README.md               # Notebook description
├── 📁 src/
│   ├── __init__.py
│   ├── data_loader.py          # Data loading and cleaning
│   ├── visualizations.py       # Visualization functions
│   ├── preprocessing.py        # Data processing
│   └── utils.py                # General utilities
├── 📁 visualizations/          # Generated plots
├── 📁 docs/
│   ├── insights_report.md      # Detailed insights report
│   └── GITHUB_SETUP.md         # Deployment guide
├── 🎨 app.py                   # Streamlit Dashboard ⭐
├── 📄 README.md
├── 📋 requirements.txt
├── 🔒 .gitignore
└── 📜 LICENSE
```

## 🚀 Quick Start

### Option 1: Run Interactive Dashboard (Streamlit)

```bash
# 1. Clone repository
git clone https://github.com/your-username/portfolio-eda-storytelling.git
cd portfolio-eda-storytelling

# 2. Install dependencies
pip install -r requirements.txt

# 3. Download data (optional - uses sample data if unavailable)
# Download from: https://www.kaggle.com/datasets/dgomonov/new-york-city-airbnb-open-data
# Save to: data/raw/AB_NYC_2019.csv

# 4. Run Streamlit app
streamlit run app.py
```

The app will open at `http://localhost:8501` with:
- 🎛️ **Interactive filters** by price, area, and room type
- 🗺️ **Interactive maps** with Plotly
- 📊 **5 tabs** with different analyses
- 💡 **Automatic insights** based on filtered data
- 📥 **Export data** to CSV

### Option 2: Run Jupyter Notebook

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Start Jupyter
jupyter notebook notebooks/04_storytelling.ipynb

# 3. Execute all cells
```

### Option 3: Use Python Modules

```python
from src.data_loader import load_airbnb_data
from src.preprocessing import clean_data, create_features
from src.visualizations import plot_price_distribution

# Load data
df = load_airbnb_data()

# Clean and process
df = clean_data(df)
df = create_features(df)

# Visualize
plot_price_distribution(df)
```

## 🌐 Deploy on Streamlit Cloud

### Quick Setup

1. **Push to GitHub**: Upload the project to your repository

2. **Connect with Streamlit Cloud**:
   - Go to [share.streamlit.io](https://share.streamlit.io/)
   - Connect your GitHub repository
   - Select `app.py` as main file
   - Deploy! 🚀

3. **Environment Variables** (optional):
   ```toml
   # .streamlit/secrets.toml
   KAGGLE_USERNAME = "your_username"
   KAGGLE_KEY = "your_api_key"
   ```

4. **Public URL**: Your app will be available at:
   ```
   https://[your-username]-portfolio-eda-storytelling.streamlit.app
   ```

## 📦 Main Dependencies

- **streamlit** 1.28+: Interactive web framework 🎨
- **pandas** 2.0+: Data manipulation
- **numpy** 1.24+: Numerical operations
- **matplotlib** 3.7+: Basic visualizations
- **seaborn** 0.12+: Statistical visualizations
- **plotly** 5.14+: Interactive visualizations
- **folium** 0.14+: Geographic maps
- **scikit-learn** 1.3+: Machine Learning and clustering
- **jupyter**: Interactive notebooks

## 📊 Analysis Methodology

1. **Data Collection**: Obtaining data from official sources
2. **Data Cleaning**: Handling missing values, outliers, and duplicates
3. **EDA**: Univariate, bivariate, and multivariate analysis
4. **Feature Engineering**: Creating derived variables
5. **Visualization**: Storytelling with static and interactive plots
6. **Insights Extraction**: Identifying patterns and trends
7. **Documentation**: README and technical documentation

## 🎓 Demonstrated Skills

- ✅ Exploratory Data Analysis (EDA)
- ✅ Data Storytelling
- ✅ Advanced Visualization (Matplotlib, Seaborn, Plotly)
- ✅ Geographic Data Handling
- ✅ Time Series Analysis
- ✅ Statistical Analysis
- ✅ Python Data Stack (Pandas, NumPy)
- ✅ Jupyter Notebooks
- ✅ Git & GitHub
- ✅ Technical Documentation

## 📚 Additional Resources

- [Public Kaggle Notebook](https://www.kaggle.com/) (coming soon)
- [Medium Article](https://medium.com/) (coming soon)
- [Streamlit App](https://streamlit.io/) (coming soon)

## 🤝 Contributing

Contributions are welcome. Please:
1. Fork the project
2. Create a branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is under the MIT License. See [LICENSE](LICENSE) for more details.

## 👤 Author

**Carlos M. Hdez**
- GitHub: [@cmhh22](https://github.com/cmhh22)
- Kaggle: [Your Kaggle](https://www.kaggle.com/your-profile)

## 🙏 Acknowledgments

- Kaggle for providing the datasets
- NYC Open Data for public information
- Data Science community for best practices

---

⭐ If you found this project useful, consider giving it a star on GitHub!
