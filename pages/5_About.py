import streamlit as st

st.set_page_config(
    page_title="CardioSense - About",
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

# ── Header ──
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("""
<p style='font-size:11.5px;font-weight:500;color:#8B2040;
          letter-spacing:1.2px;text-transform:uppercase;'>About</p>
<h1 style='margin-bottom:0.3rem;'>About CardioSense</h1>
<p style='font-size:14px;color:#5C2030;font-weight:400;margin-bottom:2rem;'>
    Everything you need to know about the model, the data, and the team behind it.
</p>
""", unsafe_allow_html=True)

st.markdown("---")
st.markdown("<br>", unsafe_allow_html=True)

# ── About the Project ──
col1, col2 = st.columns([1.5, 1], gap="large")

with col1:
    st.markdown("<h2>What is CardioSense?</h2>", unsafe_allow_html=True)
    st.markdown("""
    <p style='font-size:14px; color:#5C2030; line-height:1.8; font-weight:400;'>
        CardioSense is an AI-powered heart disease risk assessment tool built
        to make cardiac health screening more accessible. By entering a few clinical
        measurements, users receive an instant prediction of their likelihood of
        having heart disease.
    </p>
    <p style='font-size:14px; color:#5C2030; line-height:1.8; font-weight:400;'>
        The tool is designed for educational and informational use — to help people
        become more aware of their cardiac health and encourage timely medical consultation.
    </p>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style='background:white; border:1px solid #EFC0D0; border-radius:14px; padding:1.5rem;'>
        <h3 style='margin-bottom:1rem; font-size:15px;'>🔢 Model Overview</h3>
        <table style='width:100%; font-size:13px; border-collapse:collapse;'>
            <tr>
                <td style='color:#8B2040; padding:6px 0; font-weight:500;'>Algorithm</td>
                <td style='color:#3D0F1F; text-align:right;'>K-Nearest Neighbours (KNN)</td>
            </tr>
            <tr style='border-top:0.5px solid #EFC0D0;'>
                <td style='color:#8B2040; padding:6px 0; font-weight:500;'>Dataset</td>
                <td style='color:#3D0F1F; text-align:right;'>Heart Disease UCI</td>
            </tr>
            <tr style='border-top:0.5px solid #EFC0D0;'>
                <td style='color:#8B2040; padding:6px 0; font-weight:500;'>Training Records</td>
                <td style='color:#3D0F1F; text-align:right;'>918 patients</td>
            </tr>
            <tr style='border-top:0.5px solid #EFC0D0;'>
                <td style='color:#8B2040; padding:6px 0; font-weight:500;'>Features Used</td>
                <td style='color:#3D0F1F; text-align:right;'>11 clinical markers</td>
            </tr>
            <tr style='border-top:0.5px solid #EFC0D0;'>
                <td style='color:#8B2040; padding:6px 0; font-weight:500;'>Preprocessing</td>
                <td style='color:#3D0F1F; text-align:right;'>StandardScaler + OHE</td>
            </tr>
        </table>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("---")

# ── Features Used ──
st.markdown("<h2 style='margin-bottom:1.2rem;'>📊 Clinical Features Used</h2>", unsafe_allow_html=True)

features = [
    ("Age", "Patient's age in years"),
    ("Sex", "Biological sex (Male / Female)"),
    ("Chest Pain Type", "ATA, NAP, ASY, or TA"),
    ("Resting BP", "Resting blood pressure in mmHg"),
    ("Cholesterol", "Serum cholesterol in mg/dL"),
    ("Fasting Blood Sugar", "Whether fasting BS > 120 mg/dL"),
    ("Resting ECG", "Electrocardiogram result at rest"),
    ("Max Heart Rate", "Maximum heart rate achieved"),
    ("Exercise Angina", "Angina induced by exercise"),
    ("Oldpeak", "ST depression induced by exercise"),
    ("ST Slope", "Slope of the peak exercise ST segment"),
]

cols = st.columns(2, gap="medium")
for i, (name, desc) in enumerate(features):
    with cols[i % 2]:
        st.markdown(f"""
        <div style='display:flex; align-items:center; gap:12px;
                    padding:0.7rem 0; border-bottom:0.5px solid #EFC0D0;'>
            <div style='width:8px;height:8px;border-radius:50%;
                        background:#8B2040;flex-shrink:0;'></div>
            <div>
                <span style='font-size:13.5px;font-weight:500;color:#3D0F1F;'>{name}</span>
                <span style='font-size:12px;color:#5C2030;font-weight:400;'> — {desc}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("---")

# ── Disclaimer ──
st.markdown("""
<div style='background:#FDF0F4; border-radius:8px; padding:1rem 1.2rem;
            font-size:13px; color:#5C2030; line-height:1.7;'>
    <strong>⚠️ Disclaimer</strong><br>
    CardioSense is a student/research project developed for educational purposes.
    The predictions made by this tool are not a substitute for professional medical advice,
    diagnosis, or treatment. Always seek the guidance of a qualified physician or
    cardiologist with any questions you may have regarding a medical condition.
</div>
""", unsafe_allow_html=True)
