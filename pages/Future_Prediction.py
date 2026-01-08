import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from sklearn.linear_model import LinearRegression
import numpy as np
import os
from style import add_bg_from_html  # <-- This line should already be here

st.set_page_config(page_title="E-Waste Prediction", layout="wide")
add_bg_from_html()  # <-- This line should already be here

st.title("🔮 Future E-Waste Generation Prediction")

# --- DATA LOADING ---
@st.cache_data
def load_data_main(filepath):
    if os.path.exists(filepath):
        data = pd.read_csv(filepath)
        data['e_waste_total_tonnes'] = data['e_waste_total_kg'] / 1000
        return data
    else:
        return None

@st.cache_data
def load_data_products(filepath):
    if os.path.exists(filepath):
        data = pd.read_csv(filepath)
        return data
    else:
        return None

# --- Function to get historical product distribution ---
@st.cache_data
def get_product_distribution(_df_products):
    try:
        df_filtered = _df_products[
            (_df_products['generator_type'] != 'all') & 
            (_df_products['district'] != 'ALL')
        ]
        df_cleaned = df_filtered.dropna(subset=['generated_mt'])
        product_waste = df_cleaned.groupby('generator_type')['generated_mt'].sum()
        product_percentage = (product_waste / product_waste.sum()).reset_index()
        product_percentage.columns = ['product_type', 'percentage']
        product_percentage = product_percentage.sort_values(by='percentage', ascending=False)
        return product_percentage
    except Exception as e:
        st.error(f"Error analyzing product data: {e}")
        return pd.DataFrame(columns=['product_type', 'percentage'])

# --- NEW: Function to get dynamic mitigation strategies ---
def get_mitigation_strategy(product_type):
    strategies = {
        'mobile': """
        **1. Policy - Mandatory Retailer Take-Back:** Implement a 'One-in, One-out' policy where all mobile retailers (online and offline) are legally required to accept one old phone for every new one sold.
        **2. Economic - Deposit-Refund System (DRS):** Introduce a small, refundable "E-Waste Deposit" (e.g., ₹100) on the sale of new phones, redeemable by any consumer who returns an old phone to a certified collection point.
        **3. Infrastructure - Secure Collection Kiosks:** Deploy secure, data-safe collection bins and kiosks in public spaces like malls, post offices, and government buildings to build consumer trust.
        **4. Awareness - Rare Earth Recovery:** Launch a public campaign focused on the *value* of old phones, highlighting the recoverable gold, silver, and rare earth elements, shifting the narrative from "waste" to "resource".
        **5. Policy - Data Security Certification:** Create a state-run certification for recyclers in secure data-wiping. This addresses the number one consumer fear (data theft) and encourages returns.
        **6. Producer (EPR) - Collection Targets:** Aggressively enforce Extended Producer Responsibility (EPR) targets on manufacturers (Apple, Samsung, etc.), with high penalties for failing to meet collection quotas.
        """,

        'laptop': """
        **1. Policy - "Right to Repair" Act:** Introduce state-level "Right to Repair" legislation that mandates manufacturers to provide consumers and independent repair shops with access to spare parts and repair manuals.
        **2. Corporate - B2B Buy-Back Mandate:** Legally require manufacturers to offer buy-back or trade-in programs for bulk corporate purchases. Laptops from the ITES sector are a primary source of this waste.
        **3. Economic - Refurbishment Tax Credits:** Offer significant tax incentives for companies that donate their end-of-life laptops to state-certified refurbishment centers.
        **4. Infrastructure - "Refurbish for Education" Program:** Establish a state-run program to refurbish these corporate laptops and distribute them to public schools and rural libraries.
        **5. Policy - Battery & Screen EPR:** Integrate specific EPR targets for laptop *batteries* and *screens*, which are the most hazardous components and require specialized recycling.
        **6. Consumer - Longevity Awareness:** Run campaigns on "Extending Your Laptop's Life" through simple upgrades (RAM, SSDs) and proper battery care, slowing the replacement cycle.
        """,

        'desktop': """
        **1. Targeted Collection - Bulk Consumer Focus:** Prioritize collection from the largest generators: government offices, banks, universities, and ITES companies, as desktops are rarely household waste.
        **2. Infrastructure - Centralized Dismantling Hubs:** Establish specialized dismantling hubs. Desktops are bulky but easily componentized (PSU, motherboard, RAM), making them ideal for a parts-harvesting circular economy.
        **3. Policy - Ban on Landfill:** Implement an immediate and total ban on the disposal of whole desktop PCs in municipal landfills, with high fines for bulk consumers who violate this.
        **4. Policy - Government Procurement (Green):** Mandate that all future government computer tenders include a clause requiring the *vendor* to be responsible for the end-of-life collection and disposal of the old units being replaced.
        **5. Economic - Second-Hand Market:** Foster a state-certified B2B market for refurbished components and second-hand PCs, creating a new revenue stream and reducing new manufacturing.
        **6. Producer (EPR) - B2B Enforcement:** Unlike mobile phones, B2B EPR is easier to track. Strictly enforce EPR compliance on B2B-focused brands (like Dell, HP) for their enterprise sales.
        """,

        'appliance': """
        **1. Infrastructure - On-Call Bulky Waste Collection:** Set up a free, on-call municipal service for citizens to schedule at-home pickup of large appliances (fridges, washing machines, ACs). This prevents roadside dumping.
        **2. Policy - Mandatory Degassing (CFCs):** Implement a strict policy requiring all collected refrigerators and air conditioners to undergo certified degassing *before* being shredded or dismantled, to capture potent greenhouse gases (CFCs/HFCs).
        **3. Economic - "Scrappage" Incentive:** Introduce a "BEE-Up" scrappage program: offer a government-backed discount on new 5-star BEE energy-rated appliances when a consumer trades in an old, inefficient model.
        **4. Infrastructure - Zoned Recycling Parks:** Designate specific zones within district recycling parks for handling "white goods," which require different equipment (shredders, foam-separators) than other electronics.
        **5. Policy - Eco-Design Standards:** Lobby the central government to introduce "Eco-design" standards that promote modularity and repairability, requiring manufacturers to make spare parts available for at least 7-10 years.
        **6. Producer (EPR) - Fund Collection Infrastructure:** Use EPR funds from appliance manufacturers (LG, Whirlpool, etc.) to directly pay for the "On-Call Bulky Waste Collection" service, making producers pay for the logistics of their products.
        """
    }
    return strategies.get(product_type, strategies['mobile'])

# --- Function to predict district-level waste ---
def predict_districts_waste(df, future_year):
    predictions = {}
    for district in df['district'].unique():
        district_df = df[df['district'] == district]
        if len(district_df) > 1:
            X = district_df[['year']]
            y = district_df['e_waste_total_tonnes']
            model = LinearRegression()
            model.fit(X, y)
            prediction = model.predict(np.array([[future_year]]))
            predictions[district] = prediction[0]
    return pd.DataFrame(list(predictions.items()), columns=['District', 'Predicted E-Waste (Tonnes)'])

# --- MAIN PAGE LOGIC ---
data_main = load_data_main("telangana_e_waste_2006_2024.csv")
data_products = load_data_products("telangana_e_waste.csv")

if data_main is None or data_products is None:
    st.error("One or more data files not found. Please ensure 'telangana_e_waste_2006_2024.csv' and 'telangana_e_waste.csv' are in the root directory.")
else:
    st.markdown("""
    This tool uses historical data to forecast future e-waste. Select a year to see the predicted total,
    the breakdown by product type, and the suggested mitigation strategy.
    """)
    
    last_hist_year = data_main['year'].max()
    future_years = list(range(last_hist_year + 1, 2041))
    
    selected_year = st.selectbox(
        "Select a future year to predict:",
        options=future_years
    )

    if st.button("Generate Prediction"):
        with st.spinner(f"Calculating predictions for {selected_year}..."):
            district_predictions_df = predict_districts_waste(data_main, selected_year)
            
            district_predictions_df = district_predictions_df.sort_values(
                'Predicted E-Waste (Tonnes)', ascending=False
            ).reset_index(drop=True)
            
            # ✅ FIX: Add 1 to the index to start from 1, and name the index "Rank"
            district_predictions_df.index = district_predictions_df.index + 1
            district_predictions_df.index.name = 'Rank'
            
            district_predictions_df['Predicted E-Waste (Tonnes)'] = district_predictions_df['Predicted E-Waste (Tonnes)'].round(2)
            total_prediction = district_predictions_df['Predicted E-Waste (Tonnes)'].sum()
            
            product_dist_df = get_product_distribution(data_products)
            product_prediction_df = product_dist_df.copy()
            product_prediction_df['Predicted E-Waste (Tonnes)'] = product_prediction_df['percentage'] * total_prediction
            product_prediction_df = product_prediction_df.sort_values(by='Predicted E-Waste (Tonnes)', ascending=False)
            
            top_product = product_prediction_df.iloc[0]['product_type']
            mitigation_strategy = get_mitigation_strategy(top_product)
            
            st.subheader(f"Prediction Results for {selected_year}")
            st.metric(
                label="Total Predicted Statewide E-Waste",
                value=f"{total_prediction:,.2f} Tonnes"
            )
            
            tab1, tab2 = st.tabs(["Product Breakdown & Mitigation", "District-Level Prediction"])
            
            with tab1:
                st.subheader("Predicted E-Waste by Product Type")
                st.markdown(f"Based on historical data, the e-waste generated in **{selected_year}** is likely to be dominated by **{top_product}s**.")
                
                fig_pie = px.pie(
                    product_prediction_df,
                    names='product_type',
                    values='Predicted E-Waste (Tonnes)',
                    title=f'Predicted Product Breakdown for {selected_year}',
                    hole=0.3
                )
                fig_pie.update_traces(textposition='inside', textinfo='percent+label')
                st.plotly_chart(fig_pie, use_container_width=True)
                
                st.subheader(f"💡 Dynamic Mitigation Strategy: Target {top_product.capitalize()}s")

                st.markdown(mitigation_strategy.replace('\n', '  \n'), unsafe_allow_html=False)

            with tab2:
                st.subheader("Predicted E-Waste by District")
                st.markdown("This chart shows which districts are forecasted to generate the most e-waste.")
                
                fig_bar = px.bar(
                    district_predictions_df,
                    x='District',
                    y='Predicted E-Waste (Tonnes)',
                    title=f'District-wise Prediction for {selected_year}',
                    color='District'
                )
                st.plotly_chart(fig_bar, use_container_width=True)
                
                st.subheader("Predicted Data per District")
                st.dataframe(district_predictions_df, use_container_width=True)

