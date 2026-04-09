import streamlit as st
import base64
import os
from utils.ui import apply_custom_css, render_footer
from utils.auth import logout

def navigate_to(page_name):
    st.session_state.current_page = page_name
    st.rerun()

def show_dashboard():
    apply_custom_css()
    
    # Inject Custom AI Background Image for Dashboard Only
    img_path = os.path.join("assets", "diary_bg.png")
    if os.path.exists(img_path):
        with open(img_path, "rb") as image_file:
            encoded_string = base64.b64encode(image_file.read()).decode()
            
            # Subtle blend modes depending on theme
            opacity = "0.4" if st.session_state.get("theme", "light") == "light" else "0.25"
            bg_css = f"""
            <style>
            div[data-testid='stAppViewContainer'] {{
                background-image: url('data:image/png;base64,{encoded_string}');
                background-size: cover;
                background-position: center bottom;
                background-attachment: fixed;
            }}
            /* Darken image slightly so text is readable */
            div[data-testid='stAppViewContainer']::before {{
                background: linear-gradient(rgba(0,0,0,0.1), rgba(0,0,0,0.4)) !important;
                z-index: -2 !important;
            }}
            </style>
            """
            st.markdown(bg_css, unsafe_allow_html=True)
    
    st.markdown("<div style='margin-top: 5vh;'></div>", unsafe_allow_html=True)
    
    # Grand Hero Banner
    st.markdown(f"""
    <div style='text-align: center; margin-bottom: 4rem;'>
        <h1 class='main-title' style='font-size: 3.5rem !important;'>
            Welcome back, <span style="background: linear-gradient(90deg, #3B82F6, #06B6D4); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">{st.session_state.username}</span>
        </h1>
        <p class='subtitle' style='font-size: 1.2rem; max-width: 600px; margin: 0 auto;'>Select a neural synthesis engine to begin processing field-specific empirical vectors.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # 3-column Metro Grid layout for domains
    col1, col2, col3 = st.columns(3, gap="large")
    
    with col1:
        st.markdown("""
        <div class='domain-card' style='margin-bottom: 1rem;'>
            <h4>🏥 Healthcare</h4>
            <p>Analyze biomedical datasets, patient records, and clinical trials to predict health vectors.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Initialize 🚀", key="btn_health"): navigate_to("Healthcare")
        
        st.markdown("<br/>", unsafe_allow_html=True)

        st.markdown("""
        <div class='domain-card' style='margin-bottom: 1rem;'>
            <h4>🤖 Artificial Intelligence</h4>
            <p>Model neural network architectures, latent spaces, and multi-modal alignments.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Initialize 🚀", key="btn_ai"): navigate_to("Artificial Intelligence")

    with col2:
        st.markdown("""
        <div class='domain-card' style='margin-bottom: 1rem;'>
            <h4>🌍 Environment</h4>
            <p>Evaluate ecological data, climate models, and sustainability metrics for planetary impact.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Initialize 🚀", key="btn_env"): navigate_to("Environment")
        
        st.markdown("<br/>", unsafe_allow_html=True)

        st.markdown("""
        <div class='domain-card' style='margin-bottom: 1rem;'>
            <h4>🧠 Psychology</h4>
            <p>Analyze behavioral vectors, cognitive load metrics, and psychometric anomalies.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Initialize 🚀", key="btn_psych"): navigate_to("Psychology")

    with col3:
        st.markdown("""
        <div class='domain-card' style='margin-bottom: 1rem;'>
            <h4>📚 Education</h4>
            <p>Process learning analytics, neuro-pedagogy metrics, and curriculum effectiveness data.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Initialize 🚀", key="btn_edu"): navigate_to("Education")
        
        st.markdown("<br/>", unsafe_allow_html=True)

        st.markdown("""
        <div class='domain-card' style='margin-bottom: 1rem;'>
            <h4>📈 Economics</h4>
            <p>Synthesize macro-economic trends, market volatilities, and supply chain forces.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Initialize 🚀", key="btn_econ"): navigate_to("Economics")

    # Bottom Actions
    st.markdown("<hr style='margin-top: 5rem; opacity: 0.1;'/>", unsafe_allow_html=True)
    
    bot_col1, bot_col2, bot_col3, bot_col4 = st.columns([1,2,2,1])
    with bot_col2:
        if st.button("📚 Global History"): navigate_to("History")
    with bot_col3:
        if st.button("🌗 Theme Toggle"):
            st.session_state.theme = "dark" if st.session_state.get("theme", "light") == "light" else "light"
            st.rerun()
    with bot_col1:
        if st.button("🚪 Logout"): logout()
        
    render_footer()

if __name__ == "__main__":
    show_dashboard()
