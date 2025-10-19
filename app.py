import streamlit as st
import pickle
import pandas as pd

# โหลดโมเดล
with open('model-reg-67130700301.pkl', 'rb') as file:
    model = pickle.load(file)

st.title("📈 Sales Prediction App")
st.write("กรอกค่า Budget ของแต่ละช่องทางเพื่อทำนายยอดขาย (Sales)")

youtube = st.number_input("งบ YouTube", min_value=0.0, step=1.0)
tiktok = st.number_input("งบ TikTok", min_value=0.0, step=1.0)
instagram = st.number_input("งบ Instagram", min_value=0.0, step=1.0)

if st.button("Predict Sales"):
    new_data = pd.DataFrame({
        'youtube': [youtube],
        'tiktok': [tiktok],
        'instagram': [instagram]
    })
    prediction = model.predict(new_data)
    st.success(f"📊 Estimated Sales: {prediction[0]:.2f}")
