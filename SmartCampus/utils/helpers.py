import datetime
import streamlit as st
from pathlib import Path
from streamlit_option_menu import option_menu

def load_css() -> None:
    """
    Inject custom styles.css into the current streamlit session.
    """
    css_path = Path(__file__).resolve().parent.parent / "assets" / "styles.css"
    if css_path.exists():
        with open(css_path, "r", encoding="utf-8") as f:
            css_content = f.read()
        st.markdown(f"<style>{css_content}</style>", unsafe_allow_html=True)
    else:
        st.warning("styles.css file not found in assets.")

def render_top_navbar() -> None:
    """
    Render a premium glassmorphism top navigation bar containing the brand,
    current date, and user credentials.
    """
    current_time = datetime.datetime.now().strftime("%A, %b %d, %Y")
    user_name = "Guest"
    user_dept = ""
    
    if st.session_state.get("authenticated", False):
        user_name = st.session_state.current_user.get("name", "User")
        user_dept = st.session_state.current_user.get("department", "")
    
    # Top navbar layout using custom HTML and standard layout Columns
    st.markdown(f"""
    <div class="top-navbar">
        <div class="navbar-brand">
            <span class="brand-title">SmartCampus</span>
            <span class="brand-badge">v1.0.0</span>
        </div>
        <div class="navbar-center">
            <span class="navbar-time">{current_time}</span>
        </div>
        <div class="navbar-user">
            <div class="user-avatar">{user_name[0].upper() if user_name else 'U'}</div>
            <div class="user-details">
                <span class="user-name">{user_name}</span>
                <span class="user-role">{user_dept if user_dept else 'Administrator'}</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_sidebar_menu() -> str:
    """
    Render a customized sidebar menu with glassmorphism and animations.
    Returns the selected option.
    """
    # Load and display logo in the sidebar
    logo_path = Path(__file__).resolve().parent.parent / "assets" / "logo.png"
    
    with st.sidebar:
        st.markdown('<div class="sidebar-logo-container">', unsafe_allow_html=True)
        if logo_path.exists():
            st.image(str(logo_path), width=90)
        st.markdown('<div class="sidebar-title">SmartCampus</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Define menu items and icons (using bootstrap-icons / material icons styling)
        menu_items = [
            "Dashboard",
            "Students",
            "Attendance",
            "Courses",
            "Timetable",
            "Notifications",
            "Settings",
            "Logout"
        ]
        
        icons = [
            "grid-1x2-fill",       # Dashboard
            "people-fill",         # Students
            "calendar-check-fill",  # Attendance
            "book-half",           # Courses
            "clock-fill",          # Timetable
            "bell-fill",           # Notifications
            "gear-fill",           # Settings
            "box-arrow-right"      # Logout
        ]
        
        # Get active menu option from session state if present to maintain tab sync
        current_selection = st.session_state.get("active_sidebar_tab", "Dashboard")
        if current_selection not in menu_items:
            current_selection = "Dashboard"
        default_index = menu_items.index(current_selection)
        
        selected = option_menu(
            menu_title=None, # Hidden title
            options=menu_items,
            icons=icons,
            menu_icon="cast",
            default_index=default_index,
            styles={
                "container": {
                    "padding": "0px !important", 
                    "background-color": "transparent"
                },
                "icon": {
                    "color": "#6366F1", 
                    "font-size": "15px",
                    "transition": "all 0.3s ease"
                }, 
                "nav-link": {
                    "font-size": "14px", 
                    "text-align": "left", 
                    "margin": "6px 0px", 
                    "padding": "10px 15px",
                    "border-radius": "10px",
                    "color": "#374151",
                    "font-weight": "500",
                    "transition": "all 0.3s ease",
                    "background-color": "transparent"
                },
                "nav-link-selected": {
                    "background": "linear-gradient(135deg, #4F46E5 0%, #6366F1 100%)",
                    "color": "#FFFFFF",
                    "box-shadow": "0 4px 15px rgba(79, 70, 229, 0.25)",
                    "font-weight": "600"
                }
            }
        )
        
        # Save selection to session state
        st.session_state["active_sidebar_tab"] = selected
        
        # Check for logout immediately
        if selected == "Logout":
            from utils.auth import logout_user
            logout_user()
            
        return selected

def render_metric_card(
    title: str,
    value: str,
    subtitle: str,
    icon: str,
    gradient_start: str = "#4F46E5",
    gradient_end: str = "#6366F1"
) -> None:
    """
    Renders a stunning HTML KPI card with gradient background and subtle shadow.
    """
    card_html = f"""
    <div class="kpi-card" style="background: linear-gradient(135deg, {gradient_start} 0%, {gradient_end} 100%);">
        <div class="kpi-content">
            <div class="kpi-info">
                <span class="kpi-title">{title}</span>
                <span class="kpi-value">{value}</span>
                <span class="kpi-subtitle">{subtitle}</span>
            </div>
            <div class="kpi-icon-container">
                <i class="bi bi-{icon} kpi-icon"></i>
            </div>
        </div>
    </div>
    """
    st.markdown(card_html, unsafe_allow_html=True)
