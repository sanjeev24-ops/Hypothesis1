import streamlit as st
from utils.auth import init_auth
from views.login import show_login_page
from views.dashboard import show_dashboard
from views.domain_page import render_domain_page
from views.history import show_history_page

# Configure Page
st.set_page_config(
    page_title="AI Hypothesis Generator", 
    page_icon="🧠", 
    layout="centered", 
    initial_sidebar_state="expanded"
)

# Initialize authentication state
init_auth()

if not st.session_state.logged_in:
    # Display Login wall
    show_login_page()
else:
    # Authenticated Pages Setup

    # Bind domains to specific callable wrappers
    def pg_healthcare(): render_domain_page("Healthcare", "🏥")
    def pg_environment(): render_domain_page("Environment", "🌍")
    def pg_ai(): render_domain_page("Artificial Intelligence", "🤖")
    def pg_education(): render_domain_page("Education", "📚")
    def pg_psychology(): render_domain_page("Psychology", "🧠")
    def pg_economics(): render_domain_page("Economics", "📈")

    # Default routing state
    if "current_page" not in st.session_state:
        st.session_state.current_page = "Dashboard"

    page = st.session_state.current_page
    
    if page == "Dashboard":
        show_dashboard()
    elif page == "Healthcare":
        pg_healthcare()
    elif page == "Environment":
        pg_environment()
    elif page == "Artificial Intelligence":
        pg_ai()
    elif page == "Education":
        pg_education()
    elif page == "Psychology":
        pg_psychology()
    elif page == "Economics":
        pg_economics()
    elif page == "History":
        show_history_page()