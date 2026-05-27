import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="CardioSense - Predict",
    page_icon="❤️",
    layout="wide",
    initial_sidebar_state="expanded"
)

def load_css():
    with open("styles/theme.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# Hide Streamlit auto nav and page title
st.markdown("""
<style>
[data-testid="stSidebarNav"] { display: none !important; }
[data-testid="stSidebarNavItems"] { display: none !important; }
#MainMenu { display: none !important; }
footer { display: none !important; }
</style>
""", unsafe_allow_html=True)

# ── Sidebar ──
st.sidebar.markdown("""
<div style='text-align:center; padding: 1rem 0 1.5rem;'>
    <span style='font-family: Playfair Display, serif; font-size: 1.5rem; color: #8B2040;'>❤ CardioSense</span><br>
    <span style='font-size: 12px; color: #5C2030;'>Heart Disease Risk Assessment</span>
</div>
""", unsafe_allow_html=True)
st.sidebar.markdown("---")
st.sidebar.page_link("pages/1_Home.py",               label="🏠  Home")
st.sidebar.page_link("pages/2_Prediction.py",          label="🔍  Prediction")
st.sidebar.page_link("pages/3_Result.py",              label="📋  Result")
st.sidebar.page_link("pages/4_Heart_Health_Guide.py",  label="💚  Heart Health Guide")
st.sidebar.page_link("pages/5_About.py",               label="ℹ️  About")
st.sidebar.page_link("pages/6_History.py",             label="🕐  History")

# ── Load Model ──
@st.cache_resource
def load_model():
    model          = joblib.load("models/knn_model.pkl")
    scaler         = joblib.load("models/scaler.pkl")
    expected_cols  = joblib.load("models/columns.pkl")
    return model, scaler, expected_cols

model, scaler, expected_columns = load_model()

# ── Header ──
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("""
<p style='font-size:11.5px;font-weight:500;color:#8B2040;
          letter-spacing:1.2px;text-transform:uppercase;'>Assessment</p>
<h1 style='margin-bottom:0.3rem;'>Your Heart Risk Prediction</h1>
<p style='font-size:14px;color:#5C2030;font-weight:400;margin-bottom:2rem;'>
    Fill in the details below. All fields are required for an accurate result.
</p>
""", unsafe_allow_html=True)

st.markdown("---")

# ── Form ──
with st.form("prediction_form"):

    # Personal Info
    st.markdown("<h3 style='margin-bottom:1rem;'>👤 Personal Information</h3>", unsafe_allow_html=True)
    col1, col2 = st.columns(2, gap="medium")

    with col1:
        age = st.slider("Age", 18, 100, 40)
        sex = st.selectbox("Sex", ["Male", "Female"])

    with col2:
        restingBP   = st.number_input("Resting Blood Pressure (mmHg)", 80, 200, 120)
        cholesterol = st.number_input("Cholesterol (mg/dL)", 100, 400, 200)

    st.markdown("<br>", unsafe_allow_html=True)

    # Clinical Details
    st.markdown("<h3 style='margin-bottom:1rem;'>🩺 Clinical Details</h3>", unsafe_allow_html=True)
    col3, col4 = st.columns(2, gap="medium")

    with col3:
        chest_pain_type = st.selectbox("Chest Pain Type", ["ATA", "NAP", "ASY", "TA"])
        fasting_bs      = st.selectbox("Fasting Blood Sugar > 120 mg/dL", ["False", "True"])
        resting_ecg     = st.selectbox("Resting ECG", ["Normal", "ST-T wave abnormality", "Left ventricular hypertrophy"])

    with col4:
        max_hr          = st.slider("Max Heart Rate (bpm)", 60, 220, 150)
        exercise_angina = st.selectbox("Exercise Induced Angina", ["No", "Yes"])
        oldpeak         = st.slider("Oldpeak (ST depression)", 0.0, 6.0, 1.0, step=0.1)

    st.markdown("<br>", unsafe_allow_html=True)

    # Slope
    st.markdown("<h3 style='margin-bottom:1rem;'>📈 ST Slope</h3>", unsafe_allow_html=True)
    slope = st.selectbox("Slope of Peak Exercise ST Segment", ["Upsloping", "Flat", "Downsloping"])

    st.markdown("<br>", unsafe_allow_html=True)
    submitted = st.form_submit_button("❤  Run Prediction", use_container_width=True)

# ── Prediction Logic ──
if submitted:
    raw_input = {
        "Age":         age,
        "RestingBP":   restingBP,
        "Cholesterol": cholesterol,
        "FastingBS":   1 if fasting_bs == "True" else 0,
        "MaxHR":       max_hr,
        "Oldpeak":     oldpeak,
        "Sex_"              + sex:              1,
        "ChestPainType_"    + chest_pain_type:  1,
        "RestingECG_"       + resting_ecg:      1,
        "ExerciseAngina_"   + exercise_angina:  1,
        "Slope_"            + slope:            1,
    }

    input_df = pd.DataFrame([raw_input])
    for col in expected_columns:
        if col not in input_df.columns:
            input_df[col] = 0
    input_df     = input_df[expected_columns]
    scaled_input = scaler.transform(input_df)
    prediction   = model.predict(scaled_input)[0]

    # Save to session state and go to result page
    st.session_state["prediction"]  = prediction
    st.session_state["input_data"]  = {
        "Age": age, "Sex": sex, "Chest Pain": chest_pain_type,
        "Resting BP": restingBP, "Cholesterol": cholesterol,
        "Fasting BS": fasting_bs, "Resting ECG": resting_ecg,
        "Max HR": max_hr, "Exercise Angina": exercise_angina,
        "Oldpeak": oldpeak, "Slope": slope
    }

    st.switch_page("pages/3_Result.py")
