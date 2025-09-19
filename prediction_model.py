import streamlit as st
import pickle
import numpy as np

# ----------------- LOAD MODELS -----------------
heart_model = pickle.load(open("voting_model1.pkl", "rb"))
diabetes_model = pickle.load(open("voting_model.pkl", "rb"))

# ----------------- PAGE CONFIG -----------------
st.set_page_config(
    page_title="Health Prediction App",
    page_icon="🩺",
    layout="wide"
)
def app_colors(theme="default"):
    """Return color palette for the app"""
    themes = {
        "default": {
            "primary": "#3498db",   # Blue
            "secondary": "#2980b9", # Darker Blue
            "background1": "#f5f7fa",
            "background2": "#c3cfe2",
            "text": "#2980b9"
        },
        "sunset": {
            "primary": "#e67e22",   # Orange
            "secondary": "#d35400", # Darker Orange
            "background1": "#fff5e6",
            "background2": "#ffd9b3",
            "text": "#d35400"
        },
        "forest": {
            "primary": "#27ae60",   # Green
            "secondary": "#1e8449", # Darker Green
            "background1": "#eafaf1",
            "background2": "#c8f7dc",
            "text": "#1e8449"
        }
    }
    return themes.get(theme, themes["default"])

# ----------------- CUSTOM CSS -----------------
# ----------------- CUSTOM CSS -----------------
theme_choice = st.sidebar.selectbox("🎨 Choose Theme", ["default", "sunset", "forest"])
colors = app_colors(theme_choice)


st.markdown(f"""
    <style>
    .stApp {{
        background: linear-gradient(135deg, {colors['background1']}, {colors['background2']});
        font-family: 'Segoe UI', sans-serif;
        color: {colors['text']};
    }}
    label, .stText, .stNumberInput label, .stSelectbox label, .stSlider label {{
        color: {colors['text']} !important;
        font-weight: 600 !important;

    .stTabs [data-baseweb="tab"] {{
        background-color: white;
        border-radius: 10px;
        margin: 5px;
        padding: 8px 20px;
        font-weight: bold;
        color: {colors['text']};
    }}
    .stTabs [aria-selected="true"] {{
        background-color: {colors['primary']} !important;
        color: white !important;
    }}

    button[kind="primary"] {{
        background-color: {colors['primary']} !important;
        color: white !important;
        border-radius: 8px !important;
        border: none !important;
    }}
    button[kind="primary"]:hover {{
        background-color: {colors['secondary']} !important;
    }}
    </style>
""", unsafe_allow_html=True)



# ----------------- HEADER -----------------
st.title("🩺 Health Prediction App")
st.markdown("### Select a prediction type below 👇")

# ----------------- TABS -----------------
tab1, tab2 = st.tabs(["❤️ Heart Disease", "🩸 Diabetes"])

# ----------------- HEART DISEASE TAB -----------------
with tab1:
    st.subheader("Heart Disease Prediction")
    col1, col2 = st.columns(2)

    with col1:
        age = st.number_input("Age", 1, 120, key="age_hd")
        gender = st.selectbox("Gender", ["Male", "Female"], key="gender_hd")
        cholesterol = st.number_input("Cholesterol", 100, 400)
        bp = st.number_input("Blood Pressure", 50, 200)
        hr = st.number_input("Heart Rate", 30, 200)
        smoking = st.selectbox("Smoking", ["Yes", "No"], key="smoking_hd")
        exercise_hours = st.number_input("Exercise Hours per Week", 0, 40)

    with col2:
        family_history = st.selectbox("Family History", ["Yes", "No"])
        diabetes = st.selectbox("Diabetes", ["Yes", "No"])
        obesity = st.selectbox("Obesity", ["Yes", "No"])
        stress = st.slider("Stress Level", 1, 10)
        blood_sugar = st.number_input("Blood Sugar", 50, 300)
        angina = st.selectbox("Exercise Induced Angina", ["Yes", "No"])
        chest_pain = st.selectbox("Chest Pain Type", ["Type 1", "Type 2", "Type 3", "Type 4"])

    if st.button("🔍 Predict Heart Disease"):
        gender = 1 if gender == "Male" else 0
        smoking = 1 if smoking == "Yes" else 0
        family_history = 1 if family_history == "Yes" else 0
        diabetes = 1 if diabetes == "Yes" else 0
        obesity = 1 if obesity == "Yes" else 0
        angina = 1 if angina == "Yes" else 0
        chest_pain = int(chest_pain.split()[-1])

        features = np.array([[age, gender, cholesterol, bp, hr, smoking,
                              exercise_hours, family_history, diabetes, obesity,
                              stress, blood_sugar, angina, chest_pain]])

        prediction = heart_model.predict(features)[0]

        st.markdown("<div class='prediction-card'>", unsafe_allow_html=True)
        if prediction == 1:
            st.error("⚠️ High Risk of Heart Disease Detected!")
        else:
            st.success("✅ No Heart Disease Risk Detected")
        st.markdown("</div>", unsafe_allow_html=True)

# ----------------- DIABETES TAB -----------------
with tab2:
    st.subheader("Diabetes Prediction")
    col1, col2 = st.columns(2)

    with col1:
        gender = st.selectbox("Gender", ["Male", "Female"], key="gender_db")
        age = st.number_input("Age", 1, 120, key="age_db")
        hypertension = st.selectbox("Hypertension", ["Yes", "No"])
        heart_disease = st.selectbox("Heart Disease", ["Yes", "No"])

    with col2:
        smoking_history = st.selectbox("Smoking History", ["Never", "Former", "Current"],)
        bmi = st.number_input("BMI", 10.0, 60.0)
        hba1c = st.number_input("HbA1c Level", 3.0, 15.0)
        glucose = st.number_input("Blood Glucose Level", 50, 300)

    if st.button("🔍 Predict Diabetes"):
        gender = 1 if gender == "Male" else 0
        hypertension = 1 if hypertension == "Yes" else 0
        heart_disease = 1 if heart_disease == "Yes" else 0
        smoking_history = {"Never": 0, "Former": 1, "Current": 2}[smoking_history]

        features = np.array([[gender, age, hypertension, heart_disease,
                              smoking_history, bmi, hba1c, glucose]])

        prediction = diabetes_model.predict(features)[0]

        st.markdown("<div class='prediction-card'>", unsafe_allow_html=True)
        if prediction == 1:
            st.error("⚠️ High Risk of Diabetes Detected!")
        else:
            st.success("✅ No Diabetes Risk Detected")
        st.markdown("</div>", unsafe_allow_html=True)
