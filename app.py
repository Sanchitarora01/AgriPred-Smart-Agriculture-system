import streamlit as st
from crop_predict import recommend_crop
from disease_predict import predict_plant_disease
from fertilizer_model import recommend_fertilizer, get_soil_types, get_crop_types
from weather_predict import get_weather

st.set_page_config(page_title="AgriPred", layout="centered")

st.title("🌱 AgriPred – Smart Agriculture System")

menu = st.selectbox(
    "Select Service",
    [
        "Crop Recommendation",
        "Plant Disease Detection",
        "Fertilizer Recommendation",
        "Weather Information"
    ]
)

# -------------------------------
# Crop Recommendation
# -------------------------------
if menu == "Crop Recommendation":
    st.header("🌾 Crop Recommendation")

    N = st.number_input("Nitrogen", min_value=0)
    P = st.number_input("Phosphorus", min_value=0)
    K = st.number_input("Potassium", min_value=0)
    T = st.number_input("Temperature (°C)", min_value=0.0)
    H = st.number_input("Humidity (%)", min_value=0.0)
    PH = st.number_input("pH", min_value=0.0)
    R = st.number_input("Rainfall (mm)", min_value=0.0)

    if st.button("Predict Crop"):
        crop = recommend_crop([N, P, K, T, H, PH, R])
        st.success(f"✅ Recommended Crop: {crop}")

# -------------------------------
# Disease Detection (CNN)
# -------------------------------
elif menu == "Plant Disease Detection":
    st.header("🍃 Plant Disease Detection")

    img = st.file_uploader("Upload leaf image", type=["jpg", "png", "jpeg"])

    if img:
        with open("leaf.jpg", "wb") as f:
            f.write(img.getbuffer())

        st.image("leaf.jpg", caption="Uploaded Leaf")

        if st.button("Predict Disease"):
            result = predict_plant_disease("leaf.jpg")

            st.success(f"🦠 Disease Detected: {result['prediction']}")
            st.info(f"📊 Confidence: {result['confidence'] * 100:.2f}%")

# -------------------------------
# Fertilizer Recommendation
# -------------------------------
elif menu == "Fertilizer Recommendation":
    st.header("🧪 Fertilizer Recommendation")

    temperature = st.number_input("Temperature (°C)", value=25)
    humidity = st.number_input("Humidity (%)", value=50)
    moisture = st.number_input("Moisture (%)", value=30)

    soil_type = st.selectbox("Soil Type", get_soil_types())
    crop_type = st.selectbox("Crop Type", get_crop_types())

    nitrogen = st.number_input("Nitrogen (N)", value=10)
    potassium = st.number_input("Potassium (K)", value=5)
    phosphorous = st.number_input("Phosphorous (P)", value=5)

    if st.button("Predict Fertilizer"):
        fertilizer = recommend_fertilizer([
            temperature, humidity, moisture,
            soil_type, crop_type,
            nitrogen, potassium, phosphorous
        ])
        st.success(f"🌿 Recommended Fertilizer: {fertilizer}")

# -------------------------------
# Weather Information
# -------------------------------
else:
    st.header("🌦 Weather Information")

    city = st.text_input("Enter City Name")

    if st.button("Get Weather"):
        weather = get_weather(city)

        if weather is None:
            st.error("❌ City not found")
        else:
            temp, hum, desc = weather
            st.success(f"🌡 Temperature: {temp} °C")
            st.success(f"💧 Humidity: {hum} %")
            st.success(f"☁ Condition: {desc}")
