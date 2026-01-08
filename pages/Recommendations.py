import streamlit as st
import pandas as pd
import os
from style import add_bg_from_html
st.set_page_config(page_title="Recommendations", layout="wide")
add_bg_from_html()
st.title("💡 Data-Driven Recommendations")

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
    data_latest = data[data['year'] == latest_year]

    top_waste_districts = data_latest.sort_values('e_waste_total_tonnes', ascending=False)['district'].head(3).tolist()
    top_per_capita_districts = data_latest.sort_values('e_waste_per_capita_kg', ascending=False)['district'].head(3).tolist()
    low_recycling_districts = data_latest.sort_values('recycling_rate_pct', ascending=True)['district'].head(3).tolist()

    st.header("Mitigation Strategy Recommendations")
    st.markdown("Based on data from the latest year, the following strategies are suggested:")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("⚡ Instant / Short-Term Measures")
        st.markdown(f"""
        **Insight:** Districts like **{', '.join(top_waste_districts)}** show the highest total e-waste generation.
        
        **Recommendations:**
        1.  **Targeted Collection Drives:** Launch immediate, high-visibility e-waste collection drives in these hotspot districts.
        2.  **Repair/Reuse Campaigns:** Promote local repair shops and 'right-to-repair' awareness in areas with high per-capita waste, such as **{', '.join(top_per_capita_districts)}**.
        3.  **Strict Enforcement:** Increase spot-checks on informal dumping and processing units, particularly in industrial and commercial zones of high-waste districts.
        """)
    
    with col2:
        st.subheader("🏗️ Structural / Long-Term Measures")
        st.markdown(f"""
        **Insight:** Districts such as **{', '.join(low_recycling_districts)}** have the lowest recycling rates, indicating a lack of infrastructure or awareness.
        
        **Recommendations:**
        1.  **Invest in Recycling Infrastructure:** Prioritize state-backed investment or public-private partnerships (PPPs) to build formal, authorized recycling and dismantling centers in these underserved districts.
        2.  **Public Awareness Campaigns:** Launch sustained, state-wide campaigns on the importance of e-waste segregation and the hazards of informal disposal.
        3.  **Incentivize Green Manufacturing:** Offer tax benefits or subsidies for electronics manufacturers who use recycled materials or design products for easy repair and disassembly.
        """)

    st.markdown("---")
    
    st.header("Policy Recommendation Module")
    st.markdown(f"""
    **Trend Analysis:** The data shows a consistent upward trend in e-waste generation across the state.
    
    **Suggested Policy Interventions:**
    1.  **Strengthened Extended Producer Responsibility (EPR):**
        * Implement mandatory, data-driven collection targets for all electronics producers selling in Telangana.
        * Use the data from this portal to set dynamic, district-wise targets for producers.
        * Create a digital marketplace for producers to buy 'e-waste credits' from formal recyclers.

    2.  **Digital Product Passport (DPP):**
        * Pilot a DPP program for high-value electronics. This would digitally track an item from production to disposal, providing clear data on its material composition, repairability, and end-of-life recycling path.
        * This improves transparency for consumers and recyclers, maximizing resource recovery.
        
    3.  **Consumer Incentives & 'Return' Programs:**
        * Implement a state-level 'Deposit-Refund System' where consumers pay a small deposit on new electronics, refunded when the old item is returned to an authorized collection point.
        * Partner with e-commerce and retail giants to offer 'take-back' options on new deliveries.
    """)