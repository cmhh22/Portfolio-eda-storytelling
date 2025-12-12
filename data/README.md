# 📁 Data Directory

This directory contains all datasets used in the EDA Storytelling project.

## 📂 Structure

```
data/
├── raw/                # Original, immutable datasets
│   └── AB_NYC_2019.csv        # Airbnb NYC dataset
├── processed/          # Cleaned and processed datasets
│   ├── airbnb_clean.csv
│   └── airbnb_features.csv
└── README.md           # This file
```

## 📊 Dataset

### Airbnb NYC Open Data

**Source**: [Kaggle - NYC Airbnb Open Data](https://www.kaggle.com/datasets/dgomonov/new-york-city-airbnb-open-data)

**Description**: Contains ~49,000 listings from Airbnb in New York City for 2019, including:
- Location (latitude, longitude, neighborhood)
- Pricing information
- Room types
- Host information
- Reviews and ratings
- Availability

**Size**: ~5 MB  
**Format**: CSV  
**Rows**: ~48,895  
**Columns**: 16

## 📥 How to Download

### Airbnb Dataset
```bash
# Option 1: Download from Kaggle (requires API key)
kaggle datasets download -d dgomonov/new-york-city-airbnb-open-data
unzip new-york-city-airbnb-open-data.zip -d data/raw/

# Option 2: Manual download
# Visit: https://www.kaggle.com/datasets/dgomonov/new-york-city-airbnb-open-data
# Download and place in data/raw/
```

## 🔒 Data Privacy

- Raw data files are **NOT** included in version control (.gitignore)
- Only processed, anonymized data may be committed
- Follow data usage terms and conditions from original sources

## 🧹 Data Cleaning

Processed data is created using:
```python
from src.data_loader import load_airbnb_data
from src.preprocessing import clean_data, create_features

df = load_airbnb_data('data/raw/AB_NYC_2019.csv')
df_clean = clean_data(df)
df_features = create_features(df_clean)

df_clean.to_csv('data/processed/airbnb_clean.csv', index=False)
df_features.to_csv('data/processed/airbnb_features.csv', index=False)
```

## 📝 Notes

- Keep raw data immutable - never modify original files
- Document all processing steps
- Version control processed data if file size permits
- Use `.gitkeep` files to maintain empty directory structure
