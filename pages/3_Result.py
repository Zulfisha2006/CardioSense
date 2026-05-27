import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(
    page_title="CardioSense - Result",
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

# ── Guard ──
if "prediction" not in st.session_state:
    st.warning("No prediction found. Please complete the assessment first.")
    if st.button("Go to Prediction"):
        st.switch_page("pages/2_Prediction.py")
    st.stop()

prediction = st.session_state["prediction"]
data       = st.session_state.get("input_data", {})

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("""
<p style='font-size:11.5px;font-weight:500;color:#8B2040;
          letter-spacing:1.2px;text-transform:uppercase;'>Your Result</p>
<h1 style='margin-bottom:0.3rem;'>Risk Assessment Report</h1>
<p style='font-size:13px;color:#5C2030;font-weight:400;'>
    Based on the clinical inputs you provided.
</p>
""", unsafe_allow_html=True)

st.markdown("---")
st.markdown("<br>", unsafe_allow_html=True)

# ── Result Card ──
if prediction == 1:
    st.markdown("""
    <div style='background:#FCEBEB; border-left:4px solid #8B2040;
                border-radius:12px; padding:1.5rem 1.8rem; margin-bottom:1.5rem;'>
        <h2 style='color:#3D0F1F; margin:0 0 0.4rem;'>⚠️ High Risk Detected</h2>
        <p style='color:#5C2030; font-size:14px; margin:0; font-weight:400;'>
            The model indicates a <strong>high likelihood of heart disease</strong>.
            Please consult a cardiologist or medical professional as soon as possible.
        </p>
    </div>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
    <div style='background:#EAF3DE; border-left:4px solid #3B6D11;
                border-radius:12px; padding:1.5rem 1.8rem; margin-bottom:1.5rem;'>
        <h2 style='color:#173404; margin:0 0 0.4rem;'>✅ Low Risk Detected</h2>
        <p style='color:#27500A; font-size:14px; margin:0; font-weight:400;'>
            The model indicates a <strong>low likelihood of heart disease</strong>.
            Keep maintaining a healthy lifestyle and have regular check-ups.
        </p>
    </div>
    """, unsafe_allow_html=True)

# ── Input Summary ──
st.markdown("<h3 style='margin-bottom:1rem;'>📋 Your Input Summary</h3>", unsafe_allow_html=True)

cols = st.columns(4, gap="small")
items = list(data.items())

for i, (key, val) in enumerate(items):
    with cols[i % 4]:
        st.markdown(f"""
        <div style='background:white; border:1px solid #EFC0D0;
                    border-radius:10px; padding:0.9rem 1rem; margin-bottom:0.8rem;'>
            <div style='font-size:11px; color:#8B2040; font-weight:500;
                        letter-spacing:0.5px; margin-bottom:4px;'>{key.upper()}</div>
            <div style='font-size:15px; font-weight:500; color:#3D0F1F;'>{val}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── Save to History ──
if st.button("💾  Save to History"):
    record = dict(data)
    record["Result"]    = "High Risk" if prediction == 1 else "Low Risk"
    record["Timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M")

    if "history" not in st.session_state:
        st.session_state["history"] = []
    st.session_state["history"].append(record)
    st.success("Result saved to history!")

col_a, col_b = st.columns(2, gap="medium")

with col_a:
    if st.button("🔁  Run Another Prediction", use_container_width=True):
        st.switch_page("pages/2_Prediction.py")

with col_b:
    if st.button("💚  View Heart Health Guide", use_container_width=True):
        st.switch_page("pages/4_Heart_Health_Guide.py")

# ── Disclaimer ──
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("""
<div style='background:#FDF0F4; border-radius:8px; padding:0.9rem 1.2rem;
            font-size:12px; color:#5C2030;'>
    ℹ️ &nbsp; This result is generated by an AI model and is for informational purposes only.
    It is not a medical diagnosis. Always consult a qualified healthcare professional.
</div>
""", unsafe_allow_html=True)
