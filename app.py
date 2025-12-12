"""
🏠 Airbnb NYC - EDA Storytelling
Interactive Data Analysis Dashboard

Author: CMHH
Date: December 2025
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import seaborn as sns
import matplotlib.pyplot as plt
from pathlib import Path
import sys

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from src.data_loader import load_airbnb_data, create_sample_airbnb_data
from src.preprocessing import clean_data, create_features, handle_outliers
from src.visualizations import plot_geographic_map

# Page configuration
st.set_page_config(
    page_title="Airbnb NYC EDA",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #FF5A5F;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #484848;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        color: white;
    }
    .insight-box {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #FF5A5F;
    }
</style>
""", unsafe_allow_html=True)

# Cache data loading
@st.cache_data
def load_data():
    """Load and cache the dataset"""
    try:
        df = load_airbnb_data()
        if df is None or df.empty:
            st.warning("⚠️ Dataset not found. Using sample data.")
            df = create_sample_airbnb_data()
        return df
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return create_sample_airbnb_data()

@st.cache_data
def process_data(df):
    """Clean and process data"""
    try:
        df = clean_data(df)
        df = create_features(df)
        if 'price' in df.columns:
            df = handle_outliers(df, 'price')
        return df
    except Exception as e:
        st.warning(f"⚠️ Partial processing: {e}")
        return df

# Main app
def main():
    # Header
    st.markdown('<h1 class="main-header">🏠 Airbnb NYC Data Storytelling</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Exploratory Data Analysis & Interactive Insights</p>', unsafe_allow_html=True)
    
    # Load data
    with st.spinner('📊 Loading data...'):
        df_raw = load_data()
        df = process_data(df_raw.copy())
    
    # Sidebar
    st.sidebar.title("🎛️ Control Panel")
    st.sidebar.markdown("---")
    
    # Filters
    st.sidebar.subheader("🔍 Filters")
    
    # Neighbourhood group filter
    if 'neighbourhood_group' in df.columns:
        neighbourhoods = ['All'] + sorted(df['neighbourhood_group'].unique().tolist())
        selected_neighbourhood = st.sidebar.selectbox(
            "Neighbourhood Group",
            neighbourhoods
        )
        
        if selected_neighbourhood != 'All':
            df = df[df['neighbourhood_group'] == selected_neighbourhood]
    
    # Room type filter
    if 'room_type' in df.columns:
        room_types = ['All'] + sorted(df['room_type'].unique().tolist())
        selected_room_type = st.sidebar.selectbox(
            "Room Type",
            room_types
        )
        
        if selected_room_type != 'All':
            df = df[df['room_type'] == selected_room_type]
    
    # Price range filter
    price_min = float(df['price'].min())
    price_max = float(df['price'].max())
    price_range = st.sidebar.slider(
        "Price Range ($)",
        price_min, price_max,
        (price_min, price_max)
    )
    df = df[(df['price'] >= price_range[0]) & (df['price'] <= price_range[1])]
    
    st.sidebar.markdown("---")
    st.sidebar.info(f"📊 **{len(df):,}** listings selected")
    
    # Main content
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📊 Overview",
        "🗺️ Geographic",
        "💰 Price Analysis",
        "📈 Advanced Analytics",
        "💡 Insights"
    ])
    
    # Tab 1: Overview
    with tab1:
        st.header("📊 Dataset Overview")
        
        # Key metrics
        col1, col2, col3, col4, col5 = st.columns(5)
        
        with col1:
            st.metric("Total Listings", f"{len(df):,}")
        with col2:
            st.metric("Avg Price", f"${df['price'].mean():.2f}")
        with col3:
            st.metric("Median Price", f"${df['price'].median():.2f}")
        with col4:
            st.metric("Total Hosts", f"{df['host_id'].nunique():,}")
        with col5:
            st.metric("Neighbourhoods", f"{df['neighbourhood'].nunique():,}")
        
        st.markdown("---")
        
        # Data preview
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.subheader("📋 Data Sample")
            st.dataframe(df.head(10), use_container_width=True)
        
        with col2:
            st.subheader("📊 Statistics")
            st.dataframe(df[['price', 'minimum_nights', 'number_of_reviews']].describe())
        
        # Distribution by room type
        if 'room_type' in df.columns:
            st.subheader("🏠 Distribution by Room Type")
            room_type_counts = df['room_type'].value_counts()
            
            col1, col2 = st.columns([1, 1])
            
            with col1:
                fig = px.pie(
                    values=room_type_counts.values,
                    names=room_type_counts.index,
                    title="Room Type Distribution",
                    color_discrete_sequence=px.colors.sequential.RdBu
                )
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                fig = px.bar(
                    x=room_type_counts.index,
                    y=room_type_counts.values,
                    title="Listings Count by Room Type",
                    labels={'x': 'Room Type', 'y': 'Count'},
                    color=room_type_counts.values,
                    color_continuous_scale='Viridis'
                )
                st.plotly_chart(fig, use_container_width=True)
    
    # Tab 2: Geographic Analysis
    with tab2:
        st.header("🗺️ Geographic Distribution")
        
        # Interactive map
        if 'latitude' in df.columns and 'longitude' in df.columns:
            st.subheader("Interactive Map")
            
            color_by = st.selectbox(
                "Color by:",
                ['price', 'room_type', 'neighbourhood_group'] if 'neighbourhood_group' in df.columns else ['price', 'room_type']
            )
            
            fig = plot_geographic_map(df, color_column=color_by)
            st.plotly_chart(fig, use_container_width=True)
            
            # Neighbourhood statistics
            if 'neighbourhood_group' in df.columns:
                st.subheader("📊 Statistics by Neighbourhood")
                
                neighbourhood_stats = df.groupby('neighbourhood_group').agg({
                    'price': ['mean', 'median', 'count'],
                    'number_of_reviews': 'mean'
                }).round(2)
                
                neighbourhood_stats.columns = ['Avg Price', 'Median Price', 'Listings', 'Avg Reviews']
                neighbourhood_stats = neighbourhood_stats.sort_values('Listings', ascending=False)
                
                st.dataframe(neighbourhood_stats, use_container_width=True)
                
                # Visualization
                fig = px.bar(
                    neighbourhood_stats.reset_index(),
                    x='neighbourhood_group',
                    y='Avg Price',
                    title='Average Price by Neighbourhood Group',
                    color='Avg Price',
                    color_continuous_scale='Turbo'
                )
                st.plotly_chart(fig, use_container_width=True)
    
    # Tab 3: Price Analysis
    with tab3:
        st.header("💰 Price Analysis")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Price distribution
            st.subheader("📊 Price Distribution")
            fig = px.histogram(
                df,
                x='price',
                nbins=50,
                title='Price Distribution',
                marginal='box',
                color_discrete_sequence=['#FF5A5F']
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Price by room type
            st.subheader("🏠 Price by Room Type")
            if 'room_type' in df.columns:
                fig = px.box(
                    df,
                    x='room_type',
                    y='price',
                    title='Price Distribution by Room Type',
                    color='room_type',
                    color_discrete_sequence=px.colors.qualitative.Set2
                )
                st.plotly_chart(fig, use_container_width=True)
        
        # Price heatmap by neighbourhood and room type
        if 'neighbourhood_group' in df.columns and 'room_type' in df.columns:
            st.subheader("🗺️ Price Heatmap: Neighbourhood × Room Type")
            
            pivot_table = df.pivot_table(
                values='price',
                index='neighbourhood_group',
                columns='room_type',
                aggfunc='mean'
            )
            
            fig = px.imshow(
                pivot_table,
                title='Average Price by Neighbourhood & Room Type',
                labels=dict(x="Room Type", y="Neighbourhood Group", color="Avg Price"),
                color_continuous_scale='RdYlGn_r',
                aspect='auto'
            )
            st.plotly_chart(fig, use_container_width=True)
    
    # Tab 4: Advanced Analytics
    with tab4:
        st.header("📈 Advanced Analytics")
        
        # Correlation matrix
        st.subheader("🔗 Correlation Analysis")
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        
        if len(numeric_cols) > 1:
            corr_matrix = df[numeric_cols].corr()
            
            fig = px.imshow(
                corr_matrix,
                title='Correlation Matrix',
                color_continuous_scale='RdBu_r',
                aspect='auto',
                text_auto='.2f'
            )
            st.plotly_chart(fig, use_container_width=True)
        
        # Reviews analysis
        if 'number_of_reviews' in df.columns:
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("📝 Reviews Distribution")
                fig = px.histogram(
                    df,
                    x='number_of_reviews',
                    nbins=50,
                    title='Number of Reviews Distribution',
                    color_discrete_sequence=['#00D4AA']
                )
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                st.subheader("💰 Price vs Reviews")
                fig = px.scatter(
                    df.sample(min(1000, len(df))),
                    x='number_of_reviews',
                    y='price',
                    title='Price vs Number of Reviews',
                    trendline='ols',
                    color='room_type' if 'room_type' in df.columns else None,
                    opacity=0.6
                )
                st.plotly_chart(fig, use_container_width=True)
        
        # Availability analysis
        if 'availability_365' in df.columns:
            st.subheader("📅 Availability Analysis")
            
            col1, col2 = st.columns(2)
            
            with col1:
                fig = px.histogram(
                    df,
                    x='availability_365',
                    nbins=30,
                    title='Availability Distribution',
                    color_discrete_sequence=['#FF8C42']
                )
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                # Availability vs Price
                fig = px.scatter(
                    df.sample(min(1000, len(df))),
                    x='availability_365',
                    y='price',
                    title='Price vs Availability',
                    trendline='ols',
                    opacity=0.5,
                    color_discrete_sequence=['#9B59B6']
                )
                st.plotly_chart(fig, use_container_width=True)
    
    # Tab 5: Insights
    with tab5:
        st.header("💡 Key Insights & Recommendations")
        
        st.markdown("""
        <div class="insight-box">
        <h3>🎯 Main Findings</h3>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### 1. 💰 Price Patterns")
        col1, col2 = st.columns(2)
        
        with col1:
            st.info(f"""
            **Average Price:** ${df['price'].mean():.2f}
            
            **Median Price:** ${df['price'].median():.2f}
            
            **Price Range:** ${df['price'].min():.0f} - ${df['price'].max():.0f}
            """)
        
        with col2:
            if 'room_type' in df.columns:
                most_expensive = df.groupby('room_type')['price'].mean().idxmax()
                cheapest = df.groupby('room_type')['price'].mean().idxmin()
                
                st.success(f"""
                **Most Expensive Room Type:** {most_expensive}
                
                **Most Affordable:** {cheapest}
                
                **Price Spread:** {((df['price'].max() - df['price'].min()) / df['price'].mean() * 100):.1f}% variation
                """)
        
        st.markdown("### 2. 🗺️ Geographic Insights")
        if 'neighbourhood_group' in df.columns:
            top_neighbourhood = df['neighbourhood_group'].value_counts().index[0]
            avg_by_neighbourhood = df.groupby('neighbourhood_group')['price'].mean().sort_values(ascending=False)
            
            st.warning(f"""
            - **Most Popular Area:** {top_neighbourhood} with {df[df['neighbourhood_group'] == top_neighbourhood].shape[0]:,} listings
            - **Most Expensive Area:** {avg_by_neighbourhood.index[0]} (${avg_by_neighbourhood.iloc[0]:.2f} avg)
            - **Most Affordable Area:** {avg_by_neighbourhood.index[-1]} (${avg_by_neighbourhood.iloc[-1]:.2f} avg)
            """)
        
        st.markdown("### 3. 📊 Market Dynamics")
        col1, col2 = st.columns(2)
        
        with col1:
            if 'number_of_reviews' in df.columns:
                st.info(f"""
                **Total Reviews:** {df['number_of_reviews'].sum():,.0f}
                
                **Avg Reviews per Listing:** {df['number_of_reviews'].mean():.1f}
                
                **Highly Reviewed (>50):** {(df['number_of_reviews'] > 50).sum():,} listings
                """)
        
        with col2:
            if 'availability_365' in df.columns:
                st.success(f"""
                **Avg Availability:** {df['availability_365'].mean():.0f} days/year
                
                **Always Available:** {(df['availability_365'] == 365).sum():,} listings
                
                **Rarely Available (<30 days):** {(df['availability_365'] < 30).sum():,} listings
                """)
        
        st.markdown("### 4. 💼 Recommendations")
        st.markdown("""
        <div class="insight-box">
        
        **For Hosts:**
        - 🎯 Optimize pricing based on neighbourhood and room type benchmarks
        - 📸 Listings with more reviews tend to perform better - encourage guest feedback
        - 📅 Maintain good availability to increase booking potential
        
        **For Guests:**
        - 💰 Consider staying in outer boroughs for better value
        - 🏠 Private rooms offer good balance of privacy and affordability
        - 📝 Check reviews and availability as indicators of quality
        
        **For Investors:**
        - 📊 Focus on high-demand neighbourhoods with reasonable supply
        - 🏢 Entire home/apartment listings command premium prices
        - 🔄 Consider seasonal patterns and year-round availability
        
        </div>
        """, unsafe_allow_html=True)
        
        # Download section
        st.markdown("---")
        st.subheader("📥 Export Data")
        
        col1, col2 = st.columns(2)
        
        with col1:
            csv = df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📄 Download Filtered Data (CSV)",
                data=csv,
                file_name='airbnb_filtered_data.csv',
                mime='text/csv'
            )
        
        with col2:
            # Summary stats
            summary = df.describe().to_csv().encode('utf-8')
            st.download_button(
                label="📊 Download Statistics (CSV)",
                data=summary,
                file_name='airbnb_statistics.csv',
                mime='text/csv'
            )

# Footer
def add_footer():
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #888; padding: 1rem;'>
        <p>🏠 <strong>Airbnb NYC EDA Dashboard</strong> | Built with Streamlit & Python 🐍</p>
        <p>📊 Data Analysis & Visualization Portfolio Project | December 2025</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
    add_footer()
