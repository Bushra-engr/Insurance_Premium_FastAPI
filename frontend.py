import streamlit as st
import requests
import json

API_URL="http://127.0.0.1:8000/predict"

# Page Configuration
st.set_page_config(page_title="Insurance Premium Predictor", layout="centered")

st.title("🛡️ Insurance Premium Category Predictor")
st.markdown("Enter user details below to predict the insurance premium category.")

# Creating Columns for a cleaner look
col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", min_value=1, max_value=120, value=25)
    weight = st.number_input("Weight (kg)", min_value=1.0, value=65.0)
    height = st.number_input("Height (m)", min_value=0.5, max_value=2.5, value=1.7)
    income_lpa = st.number_input("Annual Income (LPA)", min_value=0.0, value=5.0)

with col2:
    smoker = st.selectbox("Are you a Smoker?", [True, False])
    city = st.text_input("City", value="Delhi")
    occupation = st.selectbox("Occupation", 
                              ['retired','freelancer','student','government_job','business_owner','unemployed','private_job'])

# --- Integration Logic ---

if st.button("Predict Premium Category"):
    # 1. Data ko JSON format mein pack karna
    payload = {
        "age": age,
        "weight": weight,
        "height": height,
        "income_lpa": income_lpa,
        "smoker": smoker,
        "city": city,
        "occupation": occupation
    }

    try:
        # 2. FastAPI backend ko request bhejna (Make sure your FastAPI is running)
        with st.spinner('Calculating...'):
            response = requests.post(API_URL, json=payload)
        
        if response.status_code == 200:
            result = response.json()
            prediction = result.get("Predicted_category")
            
            # 3. Result dikhana with styling
            st.success(f"### Predicted Category: **{prediction}**")
            
            # Optional: BMI aur baaki info bhi dikha sakte ho agar backend se mangwao toh
            st.info("Note: Prediction is based on the trained Random Forest Model.")
            
        else:
            st.error(f"Error: {response.status_code} - {response.text}")
            
    except requests.exceptions.ConnectionError:
        st.error("Bhai, pehle FastAPI server start karo! (uvicorn app:app --reload)")