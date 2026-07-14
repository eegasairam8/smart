import streamlit as st
from utils.helpers import load_css, render_top_navbar, render_sidebar_menu
from utils.config import API_KEY, APP_NAME, SECRET_KEY, DATABASE_PATH

# Page config
st.set_page_config(
    page_title="SmartCampus - Settings",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Authenticate session check
if not st.session_state.get("authenticated", False):
    st.switch_page("pages/Login.py")

# Load CSS
load_css()

# Render Navbar and Sidebar
render_top_navbar()
selected_tab = render_sidebar_menu()

# Handle sidebar navigation redirects
if selected_tab in ["Dashboard", "Students", "Attendance", "Courses", "Timetable", "Notifications"]:
    st.switch_page("pages/Dashboard.py")

# Initialise mock settings in session state if they do not exist
if "dark_theme" not in st.session_state:
    st.session_state["dark_theme"] = False

if "academic_alerts" not in st.session_state:
    st.session_state["academic_alerts"] = True

if "event_alerts" not in st.session_state:
    st.session_state["event_alerts"] = True

if "system_alerts" not in st.session_state:
    st.session_state["system_alerts"] = False

st.markdown("<h2 class='animate-fade-in-up'>Application Settings</h2>", unsafe_allow_html=True)

# Grid Layout
col_pref, col_config = st.columns([1, 1])

with col_pref:
    st.markdown("<div class='glass-panel' style='min-height: 480px;'>", unsafe_allow_html=True)
    st.markdown("### Interface Preferences")
    
    # Theme configuration
    dark_mode = st.toggle("Simulated Dark Theme Mode", value=st.session_state["dark_theme"])
    if dark_mode != st.session_state["dark_theme"]:
        st.session_state["dark_theme"] = dark_mode
        st.info("🎨 Dark theme toggled! (Theme updates will persist on subsequent tab load in full integration)")
    
    session_time = st.selectbox("Automatic Session Timeout Duration", options=["15 minutes", "30 minutes", "1 hour", "Never"])
    
    st.markdown("<hr style='margin: 20px 0; border: none; border-top: 1px solid rgba(0,0,0,0.06);' />", unsafe_allow_html=True)
    st.markdown("### Notification Settings")
    
    ac_alert = st.checkbox("Receive Academic Alerts", value=st.session_state["academic_alerts"])
    ev_alert = st.checkbox("Receive Event Notifications", value=st.session_state["event_alerts"])
    sy_alert = st.checkbox("Receive System Warnings & Bulletins", value=st.session_state["system_alerts"])
    
    if st.button("Save Preferences", type="primary"):
        st.session_state["academic_alerts"] = ac_alert
        st.session_state["event_alerts"] = ev_alert
        st.session_state["system_alerts"] = sy_alert
        st.success("🎉 Interface preferences successfully updated!")
        
    st.markdown("</div>", unsafe_allow_html=True)

with col_config:
    st.markdown("<div class='glass-panel' style='min-height: 480px;'>", unsafe_allow_html=True)
    st.markdown("### Environment configurations")
    
    # Environment status checks
    st.text_input("Application Name", value=APP_NAME, disabled=True)
    st.text_input("Local File Database Path", value=DATABASE_PATH, disabled=True)
    
    # Environment masked values
    masked_key = st.text_input("External API Integration Key", value=API_KEY, type="password", disabled=True)
    masked_secret = st.text_input("App Cryptographic Secret Key", value=SECRET_KEY, type="password", disabled=True)
    
    st.markdown("""
    <div style='background: rgba(245, 158, 11, 0.05); border-left: 4px solid #F59E0B; padding: 12px; border-radius: 6px; margin: 20px 0;'>
        <div style='font-weight: 600; color: #D97706; font-size: 13px;'>⚠️ Configuration Security Warning</div>
        <p style='font-size: 12px; color: #7F1D1D; margin: 5px 0 0 0;'>
            These settings are read-only and loaded directly from the local .env environment variables. 
            Do not share these secret keys or commit raw credentials to version control.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Access profile redirect button
    if st.button("View Account Profile Details", use_container_width=True):
        st.switch_page("pages/Profile.py")
        
    st.markdown("</div>", unsafe_allow_html=True)
