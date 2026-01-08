import streamlit as st
import pandas as pd
import plotly.express as px
import os
from style import add_bg_from_html


st.set_page_config(
    page_title="Telangana E-Waste Management Portal",
    page_icon="♻️",
    layout="wide"
)

add_bg_from_html()

# --- HEADER SECTION ---
col1, col2 = st.columns([4, 1])
with col1:
    st.title("♻️ Welcome to the Telangana E-Waste Management Portal")
with col2:
    st.image("images/telangana_map.png", width=150) # Adjust width as needed

st.sidebar.success("Select a page above to begin.")
# --- END OF HEADER SECTION ---


st.markdown("""
This portal is an interactive tool designed to help policymakers, researchers, and the public understand and manage
electronic waste (e-waste) in Telangana.

Navigate through the different pages using the sidebar to explore:
-   **Dashboard:** Visualize overall e-waste trends.
-   **Future Prediction:** Forecast future e-waste generation by district.
-   **District Ranking:** Compare districts on key e-waste metrics for any given year.
-   **Resource Recovery:** See the economic potential locked in e-waste.
-   **Recommendations:** View data-driven mitigation and policy suggestions.
""")

st.header("Showcasing Telangana")

# --- INSTRUCTION BOX IS NOW REMOVED ---

col1, col2, col3 = st.columns(3)

with col1:
    st.image("images/charminar.jpg", caption="Charminar", use_container_width=True)
with col2:
    st.image("images/golkonda.jpg", caption="Golkonda Fort", use_container_width=True)
with col3:
    st.image("images/warangal.jpg", caption="Warangal Fort", use_container_width=True)


st.header("About the Data")
st.markdown("""
The analysis in this portal is based on the `telangana_e_waste_2006_2024.csv` dataset, which contains
district-wise time-series data on e-waste generation, population, recycling rates, and potential for
resource recovery.
""")

@st.cache_data
def load_data(filepath):
    if os.path.exists(filepath):
        data = pd.read_csv(filepath)
        data['e_waste_total_tonnes'] = data['e_waste_total_kg'] / 1000
        return data
    else:
        st.error(f"Data file not found at {filepath}. Please make sure 'telangana_e_waste_2006_2024.csv' is in the root folder.")
        return pd.DataFrame()

data = load_data("telangana_e_waste_2006_2024.csv")

if not data.empty:
    st.subheader("Statewide E-Waste Generation Trend (2006-2024)")
    total_waste_per_year = data.groupby('year')['e_waste_total_tonnes'].sum().reset_index()

    fig = px.area(
        total_waste_per_year,
        x='year',
        y='e_waste_total_tonnes',
        title="Total E-Waste Generated in Telangana (in Tonnes)",
        markers=True
    )
    fig.update_layout(xaxis_title="Year", yaxis_title="E-Waste (Tonnes)")
    st.plotly_chart(fig, use_container_width=True)
else:
    st.warning("Could not load data to display chart.")