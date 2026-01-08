import streamlit as st
import pandas as pd
import plotly.express as px
import os
from style import add_bg_from_html
st.set_page_config(page_title="District Ranking", layout="wide")
add_bg_from_html()
st.title("🏆 District-Wise E-Waste Ranking")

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
    # --- YEAR SELECTOR ---
    all_years = sorted(data['year'].unique())
    selected_year = st.select_slider(
        "Select a year to view rankings:",
        options=all_years,
        value=all_years[-1] # Default to the latest year
    )
    
    st.header(f"District Rankings for {selected_year}")
    
    # Filter data based on the selected year
    data_filtered = data[data['year'] == selected_year].copy()
    
    if data_filtered.empty:
        st.warning(f"No data available for the year {selected_year}.")
    else:
        # ✅ FIX 1: Added method='min' and .astype(int) to all ranks
        data_filtered['rank_total_waste'] = data_filtered['e_waste_total_tonnes'].rank(ascending=False, method='min').astype(int)
        data_filtered['rank_per_capita'] = data_filtered['e_waste_per_capita_kg'].rank(ascending=False, method='min').astype(int)
        data_filtered['rank_recycling'] = data_filtered['recycling_rate_pct'].rank(ascending=True, method='min').astype(int)

        data_filtered['overall_rank_score'] = (
            data_filtered['rank_total_waste'] + 
            data_filtered['rank_per_capita'] + 
            data_filtered['rank_recycling']
        )
        data_filtered['overall_rank'] = data_filtered['overall_rank_score'].rank(ascending=True, method='min').astype(int)
        
        st.subheader("Overall E-Waste Hotspot Ranking")
        st.markdown("This rank identifies districts with high waste generation and low recycling rates. A lower rank (e.g., 1, 2, 3) indicates a higher priority for intervention.")
        
        df_overall = data_filtered.sort_values('overall_rank')[[
            'district', 'overall_rank', 'e_waste_total_tonnes', 'e_waste_per_capita_kg', 'recycling_rate_pct'
        ]].reset_index(drop=True)
        
        # ✅ FIX 2: Set the index to start from 1 and name it "Rank"
        df_overall.index = df_overall.index + 1
        df_overall.index.name = 'Rank'
        
        st.dataframe(df_overall, use_container_width=True) # Removed hide_index=True

        st.markdown("---")

        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader(f"Total E-Waste (Tonnes)")
            df_total = data_filtered.sort_values('e_waste_total_tonnes', ascending=False)
            fig1 = px.bar(
                df_total,
                x='district',
                y='e_waste_total_tonnes',
                title=f"Total E-Waste by District ({selected_year})",
                color='e_waste_total_tonnes',
                color_continuous_scale='Reds'
            )
            st.plotly_chart(fig1, use_container_width=True)
            
        with col2:
            st.subheader(f"E-Waste Per Capita (kg)")
            df_per_capita = data_filtered.sort_values('e_waste_per_capita_kg', ascending=False)
            fig2 = px.bar(
                df_per_capita,
                x='district',
                y='e_waste_per_capita_kg',
                title=f"E-Waste Per Capita by District ({selected_year})",
                color='e_waste_per_capita_kg',
                color_continuous_scale='Oranges'
            )
            st.plotly_chart(fig2, use_container_width=True)

        st.subheader(f"Recycling Rates (%)")
        df_recycling = data_filtered.sort_values('recycling_rate_pct', ascending=True)
        fig3 = px.bar(
            df_recycling,
            x='district',
            y='recycling_rate_pct',
            title=f"Recycling Rates by District ({selected_year})",
            color='recycling_rate_pct',
            color_continuous_scale='Greens'
        )
        fig3.update_layout(yaxis_title="Recycling Rate (%)")
        st.plotly_chart(fig3, use_container_width=True)