# 🎯 Quick Guide: Running Streamlit Dashboard

## ⚡ Installation and Execution (3 steps)

### 1️⃣ Install Streamlit

```bash
pip install streamlit
```

Or install all dependencies:
```bash
pip install -r requirements.txt
```

### 2️⃣ Run App

```bash
streamlit run app.py
```

### 3️⃣ Open in Browser

The app will automatically open at:
```
http://localhost:8501
```

---

## 🎨 Dashboard Features

### 📊 Tab 1: Overview
- Key metrics (Total listings, prices, hosts)
- Distribution by room type
- Interactive data table

### 🗺️ Tab 2: Geographic
- Interactive map with Plotly
- Color filters (price, type, area)
- Statistics by neighborhood

### 💰 Tab 3: Price Analysis
- Distribution histograms
- Box plots by room type
- Price heatmap by area

### 📈 Tab 4: Advanced Analytics
- Correlation matrix
- Reviews analysis
- Availability patterns

### 💡 Tab 5: Insights
- Automatic insights
- Recommendations for hosts/guests
- Export filtered data

---

## 🎛️ Available Filters

In the sidebar you can filter by:
- **Neighbourhood Group**: Manhattan, Brooklyn, Queens, Bronx, Staten Island
- **Room Type**: Entire home, Private room, Shared room
- **Price Range**: Dynamic slider

Filters are applied in **real-time** to all visualizations.

---

## 📦 If you don't have the data

**Don't worry!** The app automatically works with sample data if the real dataset is not found.

To use real data:
1. Download: [Airbnb NYC Dataset](https://www.kaggle.com/datasets/dgomonov/new-york-city-airbnb-open-data)
2. Save to: `data/raw/AB_NYC_2019.csv`
3. Restart app

---

## 🚀 Deploy on Streamlit Cloud

See full guide at: [`docs/STREAMLIT_DEPLOY.md`](docs/STREAMLIT_DEPLOY.md)

**Quick Deploy:**
1. Push to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io/)
3. Connect repo
4. Deploy!

Your app will be public at:
```
https://[your-username]-airbnb-eda.streamlit.app
```

---

## 🐛 Troubleshooting

### Error: "streamlit: command not found"

```bash
pip install streamlit
# Or
python -m streamlit run app.py
```

### Error: "ModuleNotFoundError: No module named 'plotly'"

```bash
pip install -r requirements.txt
```

### App is slow

The first load may take a few seconds. After that, caching makes it instant.

### Port 8501 is busy

```bash
streamlit run app.py --server.port 8502
```

---

## 📱 Mobile Responsive

The dashboard works perfectly on:
- 💻 Desktop
- 📱 Mobile
- 📱 Tablet

---

## ⌨️ Shortcuts

- `R` - Rerun app
- `Ctrl+C` - Stop server
- `Ctrl+Z` - Undo (in inputs)

---

**Enjoy your interactive dashboard! 🎉**

For more info, see [`README.md`](../README.md)
