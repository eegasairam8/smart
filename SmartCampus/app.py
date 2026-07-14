import streamlit as st

# Must be the very first Streamlit command called on a page
st.set_page_config(
    page_title="SmartCampus",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize global session states if they do not exist
if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False

if "current_user" not in st.session_state:
    st.session_state["current_user"] = None

if "active_sidebar_tab" not in st.session_state:
    st.session_state["active_sidebar_tab"] = "Dashboard"

if "remember_me" not in st.session_state:
    st.session_state["remember_me"] = False

if "remembered_email" not in st.session_state:
    st.session_state["remembered_email"] = ""

# Routing Control
if st.session_state["authenticated"]:
    # User is logged in, send them to the Dashboard
    st.switch_page("pages/Dashboard.py")
else:
    # User is not logged in, send them to the Login page
    st.switch_page("pages/Login.py")
