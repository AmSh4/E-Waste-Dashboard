import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go  # <-- Import graph_objects
import os
from style import add_bg_from_html
st.set_page_config(page_title="E-Waste Dashboard", layout="wide")
add_bg_from_html()
st.title("📈 E-Waste Dashboard")

@st.cache_data
def load_data(filepath):
    if os.path.exists(filepath):
        data = pd.read_csv(filepath)
        data['e_waste_total_tonnes'] = data['e_waste_total_kg'] / 1000
        return data
    else:
        return None

data = load_data("telangana_e_waste_2006_2024.csv")

if data is None:
    st.error("Data file not found. Please ensure 'telangana_e_waste_2006_2024.csv' is in the root directory.")
else:
    latest_year = data['year'].max()
    data_latest_year = data[data['year'] == latest_year]

    total_waste_latest = data_latest_year['e_waste_total_tonnes'].sum()
    avg_recycling_latest = data_latest_year['recycling_rate_pct'].mean()
    total_value_latest = data_latest_year['estimated_value_usd'].sum()

    st.header(f"Key Metrics ({latest_year})")
    col1, col2, col3 = st.columns(3)
    col1.metric("Total E-Waste Generated", f"{total_waste_latest:,.0f} Tonnes")
    col2.metric("Average Recycling Rate", f"{avg_recycling_latest:.2f}%")
    col3.metric("Estimated Recoverable Value", f"${total_value_latest:,.0f}")

    st.markdown("---")
    
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Total E-Waste by District (All Years)")
        district_waste = data.groupby('district')['e_waste_total_tonnes'].sum().sort_values(ascending=False).reset_index()
        fig1 = px.bar(
            district_waste.head(10),
            x='district',
            y='e_waste_total_tonnes',
            title="Top 10 E-Waste Generating Districts (Total)",
            color='district'
        )
        fig1.update_layout(xaxis_title="District", yaxis_title="E-Waste (Tonnes)")
        st.plotly_chart(fig1, use_container_width=True)

    with col2:
        st.subheader("E-Waste Per Capita by District (All Years)")
        district_per_capita = data.groupby('district')['e_waste_per_capita_kg'].mean().sort_values(ascending=False).reset_index()
        fig2 = px.bar(
            district_per_capita.head(10),
            x='district',
            y='e_waste_per_capita_kg',
            title="Top 10 Districts by Avg. E-Waste Per Capita (kg)",
            color='district'
        )
        fig2.update_layout(xaxis_title="District", yaxis_title="E-Waste Per Capita (kg)")
        st.plotly_chart(fig2, use_container_width=True)

    st.subheader("E-Waste Generation vs. Recycling Rate Over Time")
    
    data_grouped_year = data.groupby('year').agg(
        e_waste_total_tonnes=('e_waste_total_tonnes', 'sum'),
        recycling_rate_pct=('recycling_rate_pct', 'mean')
    ).reset_index()

    # --- START OF CORRECTION ---
    # Create figure with secondary y-axis
    fig3 = go.Figure()

    # Add trace for E-Waste (Tonnes)
    fig3.add_trace(go.Scatter(
        x=data_grouped_year['year'],
        y=data_grouped_year['e_waste_total_tonnes'],
        name='E-Waste (Tonnes)',
        mode='lines+markers'
    ))
    
    # Add trace for Recycling Rate (%)
    fig3.add_trace(go.Scatter(
        x=data_grouped_year['year'],
        y=data_grouped_year['recycling_rate_pct'],
        name='Recycling Rate (%)',
        mode='lines+markers',
        yaxis='y2'  # <-- Assign to the second y-axis
    ))

    # Update layout
    fig3.update_layout(
        title="Statewide E-Waste Generation and Recycling Rate",
        xaxis_title="Year",
        yaxis=dict(
            title="E-Waste (Tonnes)"
        ),
        yaxis2=dict(
            title="Recycling Rate (%)",
            overlaying='y',
            side='right'
        ),
        legend=dict(x=0, y=1.1, orientation='h')
    )
    # --- END OF CORRECTION ---
    
    st.plotly_chart(fig3, use_container_width=True)