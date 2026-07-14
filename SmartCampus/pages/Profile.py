import streamlit as st
from utils.helpers import load_css, render_top_navbar, render_sidebar_menu
from utils.database import get_user, update_user, update_user_password
from utils.auth import hash_password, verify_password

# Page config
st.set_page_config(
    page_title="SmartCampus - Profile",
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
elif selected_tab == "Settings":
    st.switch_page("pages/Settings.py")

# Retrieve current user details
current_user_email = st.session_state.current_user.get("email")
user_db_record = get_user(current_user_email)

st.markdown("<h2 class='animate-fade-in-up'>User Profile Management</h2>", unsafe_allow_html=True)

col_info, col_forms = st.columns([1, 1.5])

with col_info:
    st.markdown("<div class='glass-panel' style='text-align: center; min-height: 480px;'>", unsafe_allow_html=True)
    
    # Avatar display
    name_letter = user_db_record.get("name", "U")[0].upper()
    st.markdown(f"""
    <div style='display: inline-flex; align-items: center; justify-content: center; width: 100px; height: 100px; border-radius: 50%; background: linear-gradient(135deg, #4F46E5 0%, #6366F1 100%); color: white; font-size: 40px; font-weight: 700; margin-bottom: 20px; box-shadow: 0 10px 20px rgba(79, 70, 229, 0.15);'>
        {name_letter}
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown(f"<h3>{user_db_record.get('name')}</h3>", unsafe_allow_html=True)
    st.markdown(f"<span style='color: #6B7280; font-size: 14px;'>{user_db_record.get('email')}</span>", unsafe_allow_html=True)
    st.markdown("<hr style='margin: 20px 0; border: none; border-top: 1px solid rgba(0,0,0,0.06);' />", unsafe_allow_html=True)
    
    # Details layout
    details_html = f"""
    <div style='text-align: left; padding: 0 15px;'>
        <div style='margin-bottom: 12px;'>
            <span style='font-size: 11px; color: #9CA3AF; text-transform: uppercase; font-weight: 600;'>Student ID</span>
            <div style='font-size: 14px; font-weight: 600; color: #1F2937;'>{user_db_record.get('student_id')}</div>
        </div>
        <div style='margin-bottom: 12px;'>
            <span style='font-size: 11px; color: #9CA3AF; text-transform: uppercase; font-weight: 600;'>Department</span>
            <div style='font-size: 14px; font-weight: 600; color: #1F2937;'>{user_db_record.get('department')}</div>
        </div>
        <div style='margin-bottom: 12px;'>
            <span style='font-size: 11px; color: #9CA3AF; text-transform: uppercase; font-weight: 600;'>System Privilege</span>
            <div style='font-size: 14px; font-weight: 600; color: #10B981;'>Active Account</div>
        </div>
    </div>
    """
    st.markdown(details_html, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

with col_forms:
    tab_details, tab_password = st.tabs(["Edit Account Details", "Change Security Password"])
    
    with tab_details:
        st.markdown("<div class='glass-panel'>", unsafe_allow_html=True)
        st.markdown("### Update Profile Fields")
        
        with st.form("edit_details_form"):
            new_name = st.text_input("Full Name", value=user_db_record.get("name", ""))
            
            departments = [
                "Computer Science", 
                "Electrical Engineering", 
                "Mechanical Engineering", 
                "Business Administration", 
                "Data Science"
            ]
            init_dept = user_db_record.get("department", "Computer Science")
            dept_index = departments.index(init_dept) if init_dept in departments else 0
            new_dept = st.selectbox("Department", options=departments, index=dept_index)
            
            # Email and Student ID locked for security
            st.text_input("Email Address (Locked)", value=user_db_record.get("email"), disabled=True)
            st.text_input("Student ID (Locked)", value=user_db_record.get("student_id"), disabled=True)
            
            save_details = st.form_submit_button("Save Changes", type="primary")
            
            if save_details:
                if not new_name.strip():
                    st.error("⚠️ Full Name cannot be empty.")
                else:
                    updated_data = {
                        "name": new_name.strip(),
                        "department": new_dept
                    }
                    if update_user(current_user_email, updated_data):
                        # Update session state to reflect changes immediately
                        st.session_state.current_user["name"] = new_name.strip()
                        st.session_state.current_user["department"] = new_dept
                        st.success("🎉 Profile details updated successfully!")
                        st.rerun()
                    else:
                        st.error("❌ An error occurred updating profile record.")
        st.markdown("</div>", unsafe_allow_html=True)
        
    with tab_password:
        st.markdown("<div class='glass-panel'>", unsafe_allow_html=True)
        st.markdown("### Update Security Credentials")
        
        with st.form("change_password_form"):
            curr_pw = st.text_input("Current Password", type="password", placeholder="••••••••")
            new_pw = st.text_input("New Password", type="password", placeholder="••••••••")
            conf_pw = st.text_input("Confirm New Password", type="password", placeholder="••••••••")
            
            save_pw = st.form_submit_button("Update Password", type="primary")
            
            if save_pw:
                hashed_db_pw = user_db_record.get("password", "")
                
                if not curr_pw or not new_pw or not conf_pw:
                    st.error("⚠️ All password fields are required.")
                elif not verify_password(curr_pw, hashed_db_pw):
                    st.error("❌ Incorrect current password. Verification failed.")
                elif len(new_pw) < 6:
                    st.error("⚠️ New password must be at least 6 characters long.")
                elif new_pw != conf_pw:
                    st.error("⚠️ New password and Confirm Password do not match.")
                elif curr_pw == new_pw:
                    st.error("⚠️ New password must be different from current password.")
                else:
                    new_hashed = hash_password(new_pw)
                    if update_user_password(current_user_email, new_hashed):
                        st.success("🎉 Password updated successfully!")
                    else:
                        st.error("❌ Failed to update password in database.")
        st.markdown("</div>", unsafe_allow_html=True)
