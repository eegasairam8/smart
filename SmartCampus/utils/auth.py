import bcrypt
import streamlit as st
from typing import Dict, Any, Optional
from utils.database import get_user, get_user_by_student_id, add_user

def hash_password(password: str) -> str:
    """
    Hash a plaintext password using bcrypt.
    """
    salt = bcrypt.gensalt(rounds=12)
    hashed = bcrypt.hashpw(password.encode("utf-8"), salt)
    return hashed.decode("utf-8")

def verify_password(password: str, hashed: str) -> bool:
    """
    Verify a plaintext password against a stored bcrypt hash.
    """
    try:
        return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))
    except Exception:
        return False

def login_user(email: str, password: str) -> Optional[Dict[str, Any]]:
    """
    Authenticate a user by email and password.
    If valid, returns the user dict; otherwise returns None.
    Also handles Streamlit Session State setup.
    """
    user = get_user(email)
    if not user:
        return None
        
    hashed_password = user.get("password", "")
    if verify_password(password, hashed_password):
        # Set session state properties
        st.session_state["authenticated"] = True
        st.session_state["current_user"] = {
            "id": user.get("id"),
            "name": user.get("name"),
            "email": user.get("email"),
            "student_id": user.get("student_id"),
            "department": user.get("department")
        }
        return user
    return None

def register_user(
    name: str, 
    email: str, 
    student_id: str, 
    department: str, 
    password: str
) -> Optional[Dict[str, Any]]:
    """
    Register a new user after verifying details are unique.
    Hashes the password and records the registration in users.json.
    """
    # Clean input values
    name = name.strip()
    email = email.strip().lower()
    student_id = student_id.strip()
    department = department.strip()
    
    # Check if email is already taken
    if get_user(email):
        st.session_state["auth_error"] = "A user with this email address already exists."
        return None
        
    # Check if student ID is already taken
    if get_user_by_student_id(student_id):
        st.session_state["auth_error"] = "A user with this Student ID already exists."
        return None
        
    # Hash password and construct user database row
    hashed_pw = hash_password(password)
    user_record = {
        "name": name,
        "email": email,
        "student_id": student_id,
        "department": department,
        "password": hashed_pw
    }
    
    # Write to database
    if add_user(user_record):
        # Return user details without password hash
        user_record.pop("password", None)
        return user_record
    else:
        st.session_state["auth_error"] = "An error occurred writing data to database."
        return None

def logout_user() -> None:
    """
    Clear authentication status and flush session states.
    """
    st.session_state["authenticated"] = False
    st.session_state["current_user"] = None
    st.session_state.clear()
    st.switch_page("pages/Login.py")
