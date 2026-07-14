import re
import streamlit as st
from pathlib import Path
from utils.auth import login_user
from utils.helpers import load_css

# Page Configuration
st.set_page_config(
    page_title="SmartCampus - Login",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Load layout styles
load_css()

# Redirect if already logged in
if st.session_state.get("authenticated", False):
    st.switch_page("pages/Dashboard.py")

# Session state for password visibility
if "show_password" not in st.session_state:
    st.session_state["show_password"] = False

# Email validation helper
def is_valid_email(email: str) -> bool:
    regex = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    return bool(re.match(regex, email))

# Create the centered UI container
logo_path = Path(__file__).resolve().parent.parent / "assets" / "logo.png"

# Display custom HTML header
st.markdown('<div class="auth-wrapper animate-fade-in-up">', unsafe_allow_html=True)

col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    if logo_path.exists():
        st.image(str(logo_path), width=100)
    
    st.markdown("""
    <div class="auth-header">
        <h2 class="auth-title">Welcome Back</h2>
        <span class="auth-subtitle">Sign in to manage your campus dashboard</span>
    </div>
    """, unsafe_allow_html=True)

    # Fetch remembered credentials
    init_email = st.session_state.get("remembered_email", "")
    
    # Form fields
    email = st.text_input("Email Address", value=init_email, placeholder="name@example.com")
    
    # Show/Hide password container
    col_pw, col_toggle = st.columns([4, 1])
    with col_pw:
        pw_type = "default" if st.session_state["show_password"] else "password"
        password = st.text_input("Password", type=pw_type, placeholder="••••••••")
    with col_toggle:
        st.markdown("<div style='height: 28px;'></div>", unsafe_allow_html=True)
        show_pw = st.checkbox("Show", value=st.session_state["show_password"], key="show_pw_checkbox")
        st.session_state["show_password"] = show_pw

    # Remember Me and Forgot Password in a line
    col_rem, col_forgot = st.columns([1, 1])
    with col_rem:
        remember_me = st.checkbox("Remember Me", value=st.session_state.get("remember_me", False))
    with col_forgot:
        forgot_clicked = st.button("Forgot Password?", key="forgot_password_btn", use_container_width=True)

    if forgot_clicked:
        st.info("ℹ️ Password recovery is currently disabled in local mock mode. Please contact the administrator.")

    st.markdown("<hr style='margin: 15px 0; border: none; border-top: 1px solid rgba(0,0,0,0.1);' />", unsafe_allow_html=True)

    # Action Buttons
    col_action1, col_action2 = st.columns([1, 1])
    with col_action1:
        login_clicked = st.button("Log In", type="primary", use_container_width=True)
    with col_action2:
        register_clicked = st.button("Create Account", use_container_width=True)

    if register_clicked:
        st.switch_page("pages/Register.py")

    # Form Submission and validation
    if login_clicked:
        if not email or not password:
            st.error("⚠️ Email and password fields cannot be left blank.")
        elif not is_valid_email(email):
            st.error("⚠️ Please enter a valid email address.")
        else:
            # Attempt to login
            user = login_user(email, password)
            if user:
                # Save remember me values
                if remember_me:
                    st.session_state["remembered_email"] = email
                    st.session_state["remember_me"] = True
                else:
                    st.session_state["remembered_email"] = ""
                    st.session_state["remember_me"] = False
                
                st.success(f"🎉 Welcome back, {user.get('name')}! Redirecting...")
                # Immediate redirect
                st.switch_page("pages/Dashboard.py")
            else:
                st.error("❌ Invalid email or password. Please try again.")

st.markdown('</div>', unsafe_allow_html=True)
