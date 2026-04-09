import streamlit as st
from utils.auth import authenticate_user, register_user
from utils.ui import apply_custom_css

def show_login_page():
    apply_custom_css()
    
    # We use a 2-column split. Left = Branding, Right = Auth Card
    st.markdown("<div style='margin-top: 5vh;'></div>", unsafe_allow_html=True)
    
    left_col, right_col = st.columns([1.2, 1], gap="large")
    
    with left_col:
        st.markdown("""
        <div style="padding-top: 2rem;">
            <h1 class="main-title" style="font-size: 3.5rem !important; line-height: 1.1; margin-bottom: 1rem;">
                Transform Data Into <br/><span style="background: linear-gradient(90deg, #A855F7, #3B82F6); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">Discovery.</span>
            </h1>
            <p class="subtitle" style="font-size: 1.2rem; margin-bottom: 2rem; max-width: 90%;">
                The Antigravity Research Engine is the world's first fully localized, zero-latency heuristic inference network. Say goodbye to manual pattern recognition.
            </p>
            <div style="margin-top: 2rem;">
                <h4 style="margin-bottom: 1rem; opacity: 0.8;">Platform Capabilities:</h4>
                <ul style="list-style-type: none; padding-left: 0; line-height: 2;">
                    <li>🧬 <strong>Bio-Metric Synthesis:</strong> Uncover clinical patterns instantly.</li>
                    <li>🌍 <strong>Environmental Modeling:</strong> Process ecological shifts at scale.</li>
                    <li>🧠 <strong>Cognitive Mapping:</strong> Plot behavioral vectors flawlessly.</li>
                    <li>🔒 <strong>100% Offline Capable:</strong> Zero API dependencies. Maximum security.</li>
                </ul>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with right_col:
        st.markdown("<div class='login-container premium-card' style='margin-top: 1rem;'>", unsafe_allow_html=True)
        tab1, tab2 = st.tabs(["🔐 Authenticate", "🚀 Initialize Node"])
        
        with tab1:
            st.markdown("<h3 style='margin-bottom: 0.5rem;'>Access Network</h3>", unsafe_allow_html=True)
            st.markdown("<p style='font-size: 0.9rem; opacity: 0.7; margin-bottom: 1.5rem;'>Enter your credentials to connect to the synthesis engine.</p>", unsafe_allow_html=True)
            
            with st.form("login_form"):
                username = st.text_input("Researcher ID (Username)")
                password = st.text_input("Passcode", type="password")
                
                if st.form_submit_button("Initiate Connection"):
                    success, msg = authenticate_user(username, password)
                    if success:
                        st.session_state.current_page = "Dashboard"
                        st.rerun()
                    else:
                        st.error(msg)
                        
        with tab2:
            st.markdown("<h3 style='margin-bottom: 0.5rem;'>New Identity</h3>", unsafe_allow_html=True)
            st.markdown("<p style='font-size: 0.9rem; opacity: 0.7; margin-bottom: 1.5rem;'>Register a local node instance to begin generating hypotheses.</p>", unsafe_allow_html=True)
            
            with st.form("signup_form"):
                new_username = st.text_input("New Researcher ID")
                new_password = st.text_input("New Passcode", type="password")
                confirm_password = st.text_input("Confirm Passcode", type="password")
                
                if st.form_submit_button("Create Profile"):
                    if new_password != confirm_password:
                        st.error("Passcodes do not match. Integrity check failed.")
                    else:
                        success, msg = register_user(new_username, new_password)
                        if success:
                            st.success(msg)
                        else:
                            st.error(msg)
                            
        st.markdown("</div>", unsafe_allow_html=True)
