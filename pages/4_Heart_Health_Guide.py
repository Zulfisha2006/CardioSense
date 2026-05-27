import streamlit as st

st.set_page_config(
    page_title="CardioSense - Heart Health Guide",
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
<div style='padding: 1.5rem 0.5rem 1rem;'>
    <div style='font-family: Playfair Display, serif; font-size: 1.4rem;
                color: #8B2040; font-weight: 600; margin-bottom: 4px;'>❤ CardioSense</div>
    <div style='font-size: 11px; color: #5C2030; letter-spacing: 0.5px;'>
        Heart Disease Risk Assessment
    </div>
</div>
""", unsafe_allow_html=True)
st.sidebar.markdown("---")
st.sidebar.page_link("pages/1_Home.py",              label="🏠  Home")
st.sidebar.page_link("pages/2_Prediction.py",         label="🔍  Prediction")
st.sidebar.page_link("pages/3_Result.py",             label="📋  Result")
st.sidebar.page_link("pages/4_Heart_Health_Guide.py", label="💚  Heart Health Guide")
st.sidebar.page_link("pages/5_About.py",              label="ℹ️   About")
st.sidebar.page_link("pages/6_History.py",            label="🕐  History")

# ── Header ──
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("""
<p style='font-size:11px; font-weight:600; color:#8B2040;
          letter-spacing:2px; text-transform:uppercase; margin-bottom:6px;'>
    EDUCATION & WELLNESS
</p>
""", unsafe_allow_html=True)
st.markdown("<h1 style='margin-bottom:0.3rem;'>Heart Health Guide</h1>", unsafe_allow_html=True)
st.markdown("""
<p style='font-size:14px; color:#5C2030; font-weight:400; margin-bottom:2rem;'>
    Understand your risk factors and learn how to take care of your heart.
</p>
""", unsafe_allow_html=True)

st.markdown("---")
st.markdown("<br>", unsafe_allow_html=True)

# ── Risk Factors ──
st.markdown("<h2 style='margin-bottom:1.2rem;'>🔬 Understanding Your Risk Factors</h2>",
            unsafe_allow_html=True)

factors = [
    ("🩸  Resting Blood Pressure",
     "Normal resting BP is below 120/80 mmHg. High BP forces your heart to work harder, increasing the risk of heart disease over time.",
     "Keep it below 120/80 mmHg through diet, exercise, and medication if needed."),
    ("🧪  Cholesterol",
     "High LDL cholesterol builds up in artery walls, narrowing them and increasing heart attack risk. Normal total cholesterol is below 200 mg/dL.",
     "Reduce saturated fats, increase fibre, and exercise regularly."),
    ("🍬  Fasting Blood Sugar",
     "Fasting blood sugar above 120 mg/dL may indicate diabetes or pre-diabetes, both of which significantly raise heart disease risk.",
     "Maintain blood sugar with a low-sugar diet, regular exercise, and medical guidance."),
    ("📉  Oldpeak (ST Depression)",
     "ST depression on an ECG indicates reduced blood flow to the heart muscle during exercise. Higher values suggest greater cardiac stress.",
     "If your Oldpeak is elevated, consult a cardiologist for further evaluation."),
    ("💓  Max Heart Rate",
     "A lower maximum heart rate during exercise can indicate reduced cardiac capacity. Regular aerobic exercise improves your maximum heart rate.",
     "Aim for 150 minutes of moderate aerobic activity per week."),
    ("📈  ST Slope",
     "The slope of your ST segment during peak exercise reflects how well your heart handles stress. A flat or downsloping result may signal ischemia.",
     "Downsloping ST changes are more concerning — discuss with your doctor."),
]

for title, explanation, tip in factors:
    with st.expander(title):
        st.markdown(f"""
        <p style='font-size:14px; color:#3D0F1F; line-height:1.75; margin-bottom:1rem;'>
            {explanation}
        </p>
        <div style='background:#F7D6E3; border-left:3px solid #8B2040;
                    padding:0.8rem 1rem; border-radius:0 8px 8px 0;
                    font-size:13px; color:#3D0F1F;'>
            💡 <strong>Tip:</strong> {tip}
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("---")

# ── Health Tips ──
st.markdown("<h2 style='margin-bottom:1.2rem;'>💚 Tips to Reduce Your Risk</h2>",
            unsafe_allow_html=True)

tips = [
    ("🥗", "Eat Heart-Healthy",
     "Include fruits, vegetables, whole grains, and lean proteins. Reduce salt, sugar, and saturated fats."),
    ("🏃", "Stay Active",
     "Aim for at least 30 minutes of moderate exercise 5 days a week. Even walking counts."),
    ("🚭", "Quit Smoking",
     "Smoking damages blood vessels and dramatically raises heart disease risk. Seek support to quit."),
    ("😴", "Sleep Well",
     "Poor sleep is linked to high blood pressure and inflammation. Aim for 7–8 hours per night."),
    ("🧘", "Manage Stress",
     "Chronic stress raises blood pressure. Practice meditation, breathing exercises, or yoga."),
    ("🩺", "Regular Check-ups",
     "Get your BP, cholesterol, and blood sugar checked at least once a year, even if you feel fine."),
]

cols = st.columns(3, gap="medium")
for i, (icon, title, desc) in enumerate(tips):
    with cols[i % 3]:
        st.markdown(f"""
        <div style='background:white; border:1px solid #EFC0D0; border-radius:12px;
                    padding:1.4rem 1.2rem; margin-bottom:1rem; min-height:150px;'>
            <div style='font-size:1.6rem; margin-bottom:0.6rem;'>{icon}</div>
            <div style='font-size:14px; font-weight:600; color:#3D0F1F;
                        margin-bottom:6px;'>{title}</div>
            <div style='font-size:13px; color:#5C2030; line-height:1.65;'>{desc}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── When to See a Doctor ──
st.markdown("""
<div style='background:#FCEBEB; border-left:4px solid #8B2040;
            border-radius:0 12px 12px 0; padding:1.3rem 1.6rem;'>
    <div style='font-size:15px; font-weight:600; color:#3D0F1F;
                margin-bottom:0.6rem;'>🚨 When to See a Doctor Immediately</div>
    <p style='font-size:13.5px; color:#3D0F1F; line-height:1.8; margin:0;'>
        Chest pain or tightness &nbsp;·&nbsp; Shortness of breath at rest &nbsp;·&nbsp;
        Dizziness or fainting &nbsp;·&nbsp; Irregular heartbeat &nbsp;·&nbsp;
        Swelling in legs or feet &nbsp;·&nbsp; Pain radiating to arm, neck, or jaw.
        <br><br>
        <strong>Do not ignore these symptoms. Seek emergency medical care right away.</strong>
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("""
<div style='background:#F7D6E3; border-radius:8px; padding:0.9rem 1.2rem;
            font-size:12.5px; color:#3D0F1F;'>
    ℹ️ &nbsp; This guide is for educational purposes only and does not constitute medical advice.
    Always consult a qualified healthcare professional for personalised guidance.
</div>
""", unsafe_allow_html=True)
