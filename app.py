import streamlit as st
import pandas as pd
import random
import time

st.set_page_config(page_title="SmartFlow", layout="wide")

st.title("🚌 SmartFlow")
st.subheader("AI Powered Multilingual Smart Bus & Passenger Safety System")

tab1, tab2, tab3, tab4 = st.tabs([
    "Home",
    "Bus Tracking",
    "Crowd Status",
    "Safety Dashboard"
])

# HOME
with tab1:
    st.header("Nearby Bus Information")

    buses = pd.DataFrame({
        "Bus": ["47", "10K", "49M"],
        "ETA": ["5 mins", "8 mins", "12 mins"],
        "Crowd": ["Medium", "Low", "High"]
    })

    st.dataframe(buses)

    language = st.selectbox(
        "Select Language",
        ["English", "Telugu", "Hindi", "Tamil"]
    )

    st.success(f"Language Selected: {language}")

# TRACKING
with tab2:

    st.header("Live Bus Tracking")

    latitude = 17.3850 + random.uniform(-0.01,0.01)
    longitude = 78.4867 + random.uniform(-0.01,0.01)

    map_df = pd.DataFrame({
        "lat":[latitude],
        "lon":[longitude]
    })

    st.map(map_df)

    st.write("Bus Position Updated")

# CROWD
with tab3:

    crowd = random.choice([
        "🟢 Low",
        "🟡 Medium",
        "🔴 High"
    ])

    st.metric(
        label="Current Crowd Status",
        value=crowd
    )

# SAFETY
with tab4:

    st.header("Footboard Safety Monitor")

    unsafe = random.choice([True, False])

    if unsafe:
        st.error("⚠ Passenger detected on footboard")
        st.warning("Driver Alert Triggered")
    else:
        st.success("Safe Status")
