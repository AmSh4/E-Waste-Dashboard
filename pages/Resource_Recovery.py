import streamlit as st
import pandas as pd
import plotly.express as px
import os
from style import add_bg_from_html
st.set_page_config(page_title="Resource Recovery", layout="wide")
add_bg_from_html()
st.title("♻️ Recycling & Resource Recovery Estimation")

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
    st.header("Total Potential Recoverable Value & Materials (2006-2024)")
    
    total_value = data['estimated_value_usd'].sum()
    total_gold = data['gold_kg_recoverable'].sum()
    total_copper = data['copper_kg_recoverable'].sum()
    total_other = data['other_metals_kg'].sum()

    col1, col2 = st.columns(2)
    col1.metric("Total Estimated Economic Value", f"${total_value:,.0f}")
    col2.metric("Total Recoverable Gold", f"{total_gold:,.0f} kg")
    col1.metric("Total Recoverable Copper", f"{total_copper:,.0f} kg")
    col2.metric("Total Other Metals", f"{total_other:,.0f} kg")

    st.markdown("---")
    
    st.subheader("Potential Economic Value by District (2006-2024)")
    district_value = data.groupby('district')['estimated_value_usd'].sum().sort_values(ascending=False).reset_index()
    
    fig1 = px.bar(
        district_value,
        x='district',
        y='estimated_value_usd',
        title="Total Estimated Recoverable Value by District (Cumulative)",
        color='district'
    )
    fig1.update_layout(yaxis_title="Estimated Value (USD)")
    st.plotly_chart(fig1, use_container_width=True)
    
    st.subheader("Industrial Uses of Recovered Materials")
    st.markdown("""
    Proper recycling and resource recovery from e-waste can fuel a circular economy.
    
    -   **Gold:** Used in high-end electronics, connectors, and aerospace applications due to its high conductivity and corrosion resistance.
    -   **Copper:** Essential for wiring, printed circuit boards (PCBs), and electric motors. Recovered copper can be directly reused in new electronics and electrical infrastructure.
    -   **Other Metals (e.g., Aluminum, Iron, Tin):** Can be recycled for use in construction, automotive manufacturing, and new device casings.
    -   **Rare Earth Elements (if present):** Critical for manufacturing magnets, batteries, and display screens (e.g., in smartphones, EVs, and defense technology).
    """)