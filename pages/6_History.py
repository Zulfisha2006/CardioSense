import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="CardioSense - History",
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
          letter-spacing:1.2px;text-transform:uppercase;'>Records</p>
<h1 style='margin-bottom:0.3rem;'>Prediction History</h1>
<p style='font-size:14px;color:#5C2030;font-weight:400;margin-bottom:2rem;'>
    All predictions saved during this session.
</p>
""", unsafe_allow_html=True)

st.markdown("---")
st.markdown("<br>", unsafe_allow_html=True)

# ── History Table ──
history = st.session_state.get("history", [])

if not history:
    st.markdown("""
    <div style='background:white; border:1px solid #EFC0D0; border-radius:14px;
                padding:3rem; text-align:center;'>
        <div style='font-size:2.5rem; margin-bottom:0.8rem;'>📋</div>
        <h3 style='color:#3D0F1F; margin-bottom:0.4rem;'>No history yet</h3>
        <p style='font-size:13px; color:#5C2030; font-weight:400;'>
            Run a prediction and save the result to see it here.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🔍  Go to Prediction", use_container_width=False):
        st.switch_page("pages/2_Prediction.py")

else:
    df = pd.DataFrame(history)

    # Colour the Result column
    def highlight_result(val):
        if val == "High Risk":
            return "background-color: #FCEBEB; color: #8B2040; font-weight: 500;"
        return "background-color: #EAF3DE; color: #3B6D11; font-weight: 500;"

    styled = df.style.applymap(highlight_result, subset=["Result"])

    st.dataframe(styled, use_container_width=True, hide_index=True)

    st.markdown(f"""
    <p style='font-size:12px; color:#5C2030; margin-top:0.5rem;'>
        {len(history)} record(s) saved this session.
        History is cleared when you close the browser.
    </p>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2 = st.columns(2, gap="medium")
    with col1:
        if st.button("🔍  New Prediction", use_container_width=True):
            st.switch_page("pages/2_Prediction.py")
    with col2:
        if st.button("🗑  Clear History", use_container_width=True):
            st.session_state["history"] = []
            st.rerun()

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("""
<div style='background:#FDF0F4; border-radius:8px; padding:0.9rem 1.2rem;
            font-size:12px; color:#5C2030;'>
    ℹ️ &nbsp; History is stored in session only and will be cleared when the browser tab is closed.
</div>
""", unsafe_allow_html=True)
