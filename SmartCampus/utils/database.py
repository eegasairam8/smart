import json
import logging
from typing import Dict, List, Any, Optional
from pathlib import Path
from utils.config import USERS_DB_PATH, CAMPUS_DB_PATH

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def load_json(file_path: Path) -> Dict[str, Any]:
    """
    Safely load a JSON database file.
    If the file does not exist, return an empty dictionary.
    """
    if not file_path.exists():
        logger.warning(f"Database file not found: {file_path}. Creating new empty structure.")
        return {}
    
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError as e:
        logger.error(f"Failed to parse JSON file {file_path}: {e}")
        return {}
    except Exception as e:
        logger.error(f"Unexpected error loading JSON file {file_path}: {e}")
        return {}

def save_json(file_path: Path, data: Dict[str, Any]) -> bool:
    """
    Safely write data to a JSON database file.
    """
    try:
        # Ensure target directory exists
        file_path.parent.mkdir(parents=True, exist_ok=True)
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        return True
    except Exception as e:
        logger.error(f"Failed to save JSON database to {file_path}: {e}")
        return False

# --- User Table CRUD operations ---

def get_users_list() -> List[Dict[str, Any]]:
    """Get the full list of users from users.json."""
    data = load_json(USERS_DB_PATH)
    return data.get("users", [])

def save_users_list(users: List[Dict[str, Any]]) -> bool:
    """Save the full list of users to users.json."""
    return save_json(USERS_DB_PATH, {"users": users})

def get_user(email: str) -> Optional[Dict[str, Any]]:
    """
    Retrieve a user dict by email (case-insensitive).
    """
    users = get_users_list()
    for user in users:
        if user.get("email", "").strip().lower() == email.strip().lower():
            return user
    return None

def get_user_by_student_id(student_id: str) -> Optional[Dict[str, Any]]:
    """
    Retrieve a user dict by Student ID (case-insensitive).
    """
    users = get_users_list()
    for user in users:
        if user.get("student_id", "").strip().lower() == student_id.strip().lower():
            return user
    return None

def add_user(user_data: Dict[str, Any]) -> bool:
    """
    Add a new user to users.json.
    Ensures email uniqueness before insertion.
    """
    email = user_data.get("email")
    if not email:
        logger.error("Failed to add user: Missing email.")
        return False
        
    if get_user(email):
        logger.warning(f"Registration aborted: User with email {email} already exists.")
        return False
        
    users = get_users_list()
    
    # Calculate next user ID
    next_id = max([u.get("id", 0) for u in users], default=0) + 1
    user_data["id"] = next_id
    
    users.append(user_data)
    return save_users_list(users)

def update_user(email: str, updated_fields: Dict[str, Any]) -> bool:
    """
    Update a user's details. Does not modify the password field directly.
    """
    users = get_users_list()
    updated = False
    
    for i, user in enumerate(users):
        if user.get("email", "").strip().lower() == email.strip().lower():
            # Update matching fields, preserving existing fields like password or ID
            for key, val in updated_fields.items():
                if key not in ["id", "password"]:
                    users[i][key] = val
            updated = True
            break
            
    if updated:
        return save_users_list(users)
    return False

def update_user_password(email: str, hashed_pw: str) -> bool:
    """
    Update a user's hashed password securely.
    """
    users = get_users_list()
    updated = False
    
    for i, user in enumerate(users):
        if user.get("email", "").strip().lower() == email.strip().lower():
            users[i]["password"] = hashed_pw
            updated = True
            break
            
    if updated:
        return save_users_list(users)
    return False

# --- Campus Table Operations ---

def get_campus_data() -> Dict[str, Any]:
    """Retrieve all campus records."""
    return load_json(CAMPUS_DB_PATH)

def save_campus_data(data: Dict[str, Any]) -> bool:
    """Write campus data to campus.json."""
    return save_json(CAMPUS_DB_PATH, data)
