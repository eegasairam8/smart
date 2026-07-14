import re
import time
import streamlit as st
from pathlib import Path
from utils.auth import register_user
from utils.helpers import load_css

# Page Configuration
st.set_page_config(
    page_title="SmartCampus - Register",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Load layout styles
load_css()

# Redirect if already logged in
if st.session_state.get("authenticated", False):
    st.switch_page("pages/Dashboard.py")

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
        <h2 class="auth-title">Create Account</h2>
        <span class="auth-subtitle">Join the SmartCampus network today</span>
    </div>
    """, unsafe_allow_html=True)

    # Form Fields
    full_name = st.text_input("Full Name", placeholder="John Doe")
    email = st.text_input("Email Address", placeholder="john.doe@example.com")
    
    col_id, col_dept = st.columns([1, 1])
    with col_id:
        student_id = st.text_input("Student ID", placeholder="SC123")
    with col_dept:
        departments = [
            "Computer Science", 
            "Electrical Engineering", 
            "Mechanical Engineering", 
            "Business Administration", 
            "Data Science"
        ]
        department = st.selectbox("Department", options=departments)

    password = st.text_input("Password", type="password", placeholder="••••••••")
    confirm_password = st.text_input("Confirm Password", type="password", placeholder="••••••••")

    st.markdown("<hr style='margin: 15px 0; border: none; border-top: 1px solid rgba(0,0,0,0.1);' />", unsafe_allow_html=True)

    # Action Buttons
    col_action1, col_action2 = st.columns([1, 1])
    with col_action1:
        submit_clicked = st.button("Sign Up", type="primary", use_container_width=True)
    with col_action2:
        back_to_login = st.button("Back to Login", use_container_width=True)

    if back_to_login:
        st.switch_page("pages/Login.py")

    # Form Validation and Submission
    if submit_clicked:
        # Standard input validations
        if not full_name or not email or not student_id or not password or not confirm_password:
            st.error("⚠️ All input fields are required.")
        elif not is_valid_email(email):
            st.error("⚠️ Please enter a valid email address.")
        elif len(password) < 6:
            st.error("⚠️ Password must be at least 6 characters long.")
        elif password != confirm_password:
            st.error("⚠️ Password and Confirm Password do not match.")
        else:
            # Clear previous errors
            st.session_state.pop("auth_error", None)
            
            # Register user
            user = register_user(
                name=full_name,
                email=email,
                student_id=student_id,
                department=department,
                password=password
            )
            
            if user:
                st.success("🎉 Account created successfully! Redirecting to login...")
                time.sleep(1.5)
                st.switch_page("pages/Login.py")
            else:
                # Retrieve the error message set in register_user
                err_msg = st.session_state.get("auth_error", "Failed to register user.")
                st.error(f"❌ {err_msg}")

st.markdown('</div>', unsafe_allow_html=True)
