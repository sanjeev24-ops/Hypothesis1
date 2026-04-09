import os
import json
import hashlib
import streamlit as st

DATA_DIR = "data"
USER_FILE = os.path.join(DATA_DIR, "users.json")

def init_auth():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
    if not os.path.exists(USER_FILE):
        with open(USER_FILE, "w") as f:
            # Inject a default admin account for easy access during the hackathon
            default_users = {"admin": hash_password("admin")}
            json.dump(default_users, f)
            
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False
    if "username" not in st.session_state:
        st.session_state.username = None

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(username, password):
    with open(USER_FILE, "r") as f:
        users = json.load(f)
    
    if username in users:
        return False, "Username already exists."
    
    users[username] = hash_password(password)
    with open(USER_FILE, "w") as f:
        json.dump(users, f)
    
    return True, "Registration successful! Please log in."

def authenticate_user(username, password):
    with open(USER_FILE, "r") as f:
        users = json.load(f)
    
    if username in users and users[username] == hash_password(password):
        st.session_state.logged_in = True
        st.session_state.username = username
        return True, "Login successful!"
    return False, "Invalid username or password."

def logout():
    st.session_state.logged_in = False
    st.session_state.username = None
    st.rerun()
