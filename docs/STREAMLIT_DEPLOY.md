# 🚀 Streamlit Deployment Guide

## Local Development

### 1. Run Locally

```bash
# Install dependencies
pip install -r requirements.txt

# Run app
streamlit run app.py
```

The app will open at `http://localhost:8501`

### 2. Local Configuration (optional)

Create `.streamlit/config.toml`:

```toml
[theme]
primaryColor = "#FF5A5F"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F2F6"
textColor = "#262730"
font = "sans serif"

[server]
port = 8501
enableCORS = false
enableXsrfProtection = true
maxUploadSize = 200
```

---

## Deploy on Streamlit Cloud

### Step 1: Prepare Repository

1. **Commit all files**:
```bash
git add .
git commit -m "Add Streamlit app"
git push origin main
```

2. **Verify structure**:
```
portfolio-eda-storytelling/
├── app.py                  ✅ Main file
├── requirements.txt        ✅ Dependencies
├── src/                    ✅ Source code
├── data/                   ✅ Data folder
└── .streamlit/             ⚠️ Optional config
    └── config.toml
```

### Step 2: Deploy on Streamlit Cloud

1. **Go to [share.streamlit.io](https://share.streamlit.io/)**

2. **Sign in with GitHub**

3. **New app**:
   - Repository: `your-username/portfolio-eda-storytelling`
   - Branch: `main`
   - Main file path: `app.py`
   - App URL (custom): `airbnb-eda` (optional)

4. **Advanced settings** (optional):
   - Python version: `3.9`
   - Secrets: Add if you need API keys

5. **Deploy!** 🚀

### Step 3: Configure Secrets (Optional)

If you need Kaggle API keys or other services:

```toml
# In Streamlit Cloud Dashboard > App settings > Secrets
KAGGLE_USERNAME = "your_username"
KAGGLE_KEY = "your_api_key"
```

Access in `app.py`:
```python
import streamlit as st

username = st.secrets["KAGGLE_USERNAME"]
key = st.secrets["KAGGLE_KEY"]
```

### Step 4: Public URL

Your app will be available at:
```
https://[your-username]-airbnb-eda.streamlit.app
```

Or if you used a custom URL:
```
https://airbnb-eda.streamlit.app
```

---

## Maintenance and Updates

### Update App

```bash
# 1. Make code changes
# 2. Commit and push
git add .
git commit -m "Update: description of changes"
git push origin main

# 3. Streamlit Cloud auto-detects and redeploys
```

### Monitoring

- **Logs**: View in Streamlit Cloud dashboard
- **Analytics**: Viewers, sessions, uptime
- **Errors**: Real-time stack traces

### Reboot App

If the app has issues:
1. Go to Streamlit Cloud dashboard
2. Click on "⋮" menu
3. "Reboot app"

---

## Production Optimization

### 1. Caching

```python
@st.cache_data
def load_data():
    """Cache data loading"""
    return pd.read_csv('data/raw/AB_NYC_2019.csv')

@st.cache_resource
def train_model():
    """Cache expensive computations"""
    return KMeans(n_clusters=4).fit(X)
```

### 2. Performance

```python
# Use sample for heavy visualizations
df_sample = df.sample(min(2000, len(df)))

# Lazy loading data
if 'data' not in st.session_state:
    st.session_state.data = load_data()
```

### 3. Error Handling

```python
try:
    df = load_airbnb_data()
except FileNotFoundError:
    st.warning("⚠️ Dataset not found. Using sample data.")
    df = create_sample_airbnb_data()
```

---

## Streamlit Cloud Limitations

| Resource | Free Tier | Paid |
|----------|-----------|------|
| RAM | 1 GB | Configurable |
| CPU | Shared | Dedicated |
| Storage | 1 GB | 10+ GB |
| Apps | 1 public + 3 private | Unlimited |
| Uptime | Community support | 99.9% SLA |

### Free Tier Solutions

1. **Large data**: Use sample or filters
2. **ML models**: Pre-train and save as pickle
3. **Images**: Optimize size and use compressed formats
4. **Timeout**: Reduce initial load time

---

## Troubleshooting

### Error: "ModuleNotFoundError"

```bash
# Verify requirements.txt includes all packages
pip freeze > requirements.txt
```

### Error: "Memory limit exceeded"

```python
# Reduce data size
df = df.sample(frac=0.1)  # 10% sample

# Use efficient dtypes
df['category_col'] = df['category_col'].astype('category')
```

### Error: "App taking too long to load"

```python
# Move heavy loading after initial UI
st.title("App Title")  # Show first

with st.spinner("Loading data..."):
    df = load_data()  # Load after
```

### App not updating

```bash
# 1. Clear cache
# In app: Settings > Clear cache

# 2. Force redeploy
git commit --allow-empty -m "Trigger redeploy"
git push origin main
```

---

## Additional Resources

- 📚 [Streamlit Docs](https://docs.streamlit.io/)
- 🎨 [Gallery](https://streamlit.io/gallery)
- 💬 [Community Forum](https://discuss.streamlit.io/)
- 🐙 [GitHub](https://github.com/streamlit/streamlit)

---

**Your app is ready for the world! 🌍**
