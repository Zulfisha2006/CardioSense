import streamlit as st

st.set_page_config(
    page_title="CardioSense - Home",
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
    <div style='font-size: 11px; color: #993556; letter-spacing: 0.5px;'>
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

# ── Hero ──
st.markdown("<br>", unsafe_allow_html=True)

col1, col2 = st.columns([1.1, 1], gap="large")

with col1:
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("""
    <div style='display:inline-flex; align-items:center; gap:8px;
                background:#F7D6E3; color:#8B2040;
                font-size:12px; font-weight:600;
                padding:6px 14px; border-radius:20px;
                letter-spacing:0.5px; margin-bottom:1.2rem;'>
        <span style='width:7px;height:7px;border-radius:50%;
                     background:#8B2040;display:inline-block;'></span>
        HEART DISEASE RISK ASSESSMENT
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <h1 style='margin-bottom:1rem;'>
        Know your heart,<br>
        <em style='color:#8B2040; font-style:italic;'>before it speaks</em>
    </h1>
    """, unsafe_allow_html=True)

    st.markdown("""
    <p style='font-size:15.5px; color:#5C2030; line-height:1.8;
              font-weight:400; margin-bottom:2.2rem; max-width:430px;'>
        Answer a few clinical questions and receive a personalised
        heart disease risk assessment — helping you take informed
        steps towards a healthier heart.
    </p>
    """, unsafe_allow_html=True)

    if st.button("❤  Check My Risk", key="hero_cta"):
        st.switch_page("pages/2_Prediction.py")

with col2:
    # ── Swap comment below once you have your image ──
    st.image("assets/hero_image.jpg", use_container_width=True)
    
    
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("---")

# ── How It Works ──
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("""
<p style='font-size:11px; font-weight:600; color:#8B2040;
          letter-spacing:2px; text-transform:uppercase; margin-bottom:6px;'>
    HOW IT WORKS
</p>
""", unsafe_allow_html=True)
st.markdown("<h2 style='margin-bottom:1.8rem;'>Three steps to clarity</h2>",
            unsafe_allow_html=True)

c1, c2, c3 = st.columns(3, gap="medium")

steps = [
    ("01", "📝", "Enter Your Details",
     "Fill in your age, vitals, and clinical markers through a simple guided form."),
    ("02", "⚙️", "AI Analyses Your Data",
     "Our model processes your inputs against a validated clinical dataset instantly."),
    ("03", "📋", "Receive Your Report",
     "Get a clear risk result, input summary, and personalised health guidance."),
]

for col, (num, icon, title, desc) in zip([c1, c2, c3], steps):
    with col:
        st.markdown(f"""
        <div style='background:white; border-radius:14px;
                    border:1px solid #EFC0D0; padding:1.8rem 1.5rem;
                    height:100%;'>
            <div style='font-family:Playfair Display,serif; font-size:2.4rem;
                        color:#F0C0D0; line-height:1; margin-bottom:0.9rem;
                        font-weight:600;'>{num}</div>
            <div style='width:38px;height:38px;border-radius:10px;
                        background:#F7D6E3;display:flex;align-items:center;
                        justify-content:center;font-size:18px;
                        margin-bottom:0.9rem;'>{icon}</div>
            <div style='font-size:15px; font-weight:600; color:#3D0F1F;
                        margin-bottom:8px;'>{title}</div>
            <div style='font-size:13.5px; color:#5C2030; font-weight:400;
                        line-height:1.65;'>{desc}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# ── Disclaimer ──
st.markdown("""
<div style='background:#F7D6E3; border-radius:10px; padding:1rem 1.4rem;
            font-size:13px; color:#5C2030; line-height:1.6;'>
    <strong>ℹ️ Disclaimer:</strong> CardioSense is for informational purposes only.
    It does not replace professional medical advice, diagnosis, or treatment.
    Always consult a qualified healthcare professional.
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── Footer ──
st.markdown("""
<div style='background:#3D0F1F; padding:1.6rem 2rem; border-radius:14px;
            display:flex; justify-content:space-between; align-items:center;'>
    <span style='font-family:Playfair Display,serif; font-size:1.2rem;
                 color:white; font-weight:600;'>❤ CardioSense</span>
    <span style='font-size:12px; color:#F0B8CB;'>
        © 2025 CardioSense · For informational purposes only
    </span>
</div>
""", unsafe_allow_html=True)
