# import streamlit as st
# import pickle
# import numpy as np
# import pandas as pd

# # -----------------------------
# # Load trained model
# # -----------------------------
# # yaha tumhe apna model save karna hoga pickle se notebook me
# # Example: pickle.dump(model, open("model.pkl", "wb"))
# model = pickle.load(open("model.pkl", "rb"))

# st.set_page_config(page_title="Random Forest Predictor", page_icon="🌳", layout="centered")

# # -----------------------------
# # Title and description
# # -----------------------------
# st.title("🌳 Random Forest Prediction App")
# st.write("Enter the input values and get prediction using trained Random Forest Model.")

# # -----------------------------
# # User input fields
# # -----------------------------
# def user_input_features():
#     # Example: Agar dataset me ye columns the to input boxes banenge
#     # Tum apne dataset ke columns ke hisab se yaha fields add/change karna
#     col1 = st.number_input("Feature 1", min_value=0.0, max_value=1000.0, value=10.0)
#     col2 = st.number_input("Feature 2", min_value=0.0, max_value=1000.0, value=20.0)
#     col3 = st.number_input("Feature 3", min_value=0.0, max_value=1000.0, value=30.0)
#     col4 = st.number_input("Feature 4", min_value=0.0, max_value=1000.0, value=40.0)

#     data = {
#         "feature1": col1,
#         "feature2": col2,
#         "feature3": col3,
#         "feature4": col4
#     }
#     features = pd.DataFrame(data, index=[0])
#     return features

# input_df = user_input_features()

# # -----------------------------
# # Prediction
# # -----------------------------
# if st.button("🔮 Predict"):
#     prediction = model.predict(input_df)
#     st.success(f"✅ Prediction: {prediction[0]}")

import streamlit as st
import pickle
import numpy as np

# ---------------------------
# Load Trained Model
# ---------------------------
model = pickle.load(open("model.pkl", "rb"))  # apna model file ka naam

st.title("🚗 Car Price Prediction App")
st.write("Is app se aap apni gaadi ki *selling price* predict kar sakte ho.")

# ---------------------------
# User Inputs
# ---------------------------
st.header("Enter Car Details:")

year = st.number_input("Year of Purchase", min_value=1990, max_value=2025, value=2015)
present_price = st.number_input("Present Price (in lakhs)", min_value=0.0, max_value=50.0, value=5.0)
kms_driven = st.number_input("Kms Driven", min_value=0, max_value=1000000, value=50000)

fuel_type = st.selectbox("Fuel Type", ["Petrol", "Diesel", "CNG"])
seller_type = st.selectbox("Seller Type", ["Dealer", "Individual"])
transmission = st.selectbox("Transmission", ["Manual", "Automatic"])
owner = st.number_input("Number of Previous Owners", min_value=0, max_value=5, value=0)

# Encoding categorical values (same encoding as training time)
fuel_map = {"Petrol": 0, "Diesel": 1, "CNG": 2}
seller_map = {"Dealer": 0, "Individual": 1}
transmission_map = {"Manual": 0, "Automatic": 1}

fuel_val = fuel_map[fuel_type]
seller_val = seller_map[seller_type]
trans_val = transmission_map[transmission]

# Final feature array (Selling_Price excluded since it's target)
features = np.array([[year, present_price, kms_driven, fuel_val, seller_val, trans_val, owner]])

# ---------------------------
# Prediction
# ---------------------------
if st.button("Predict Selling Price"):
    prediction = model.predict(features)
    st.subheader("💰 Predicted Selling Price:")
    st.success(f"₹ {round(prediction[0], 2)} lakhs")