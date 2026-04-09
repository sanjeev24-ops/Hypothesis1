import streamlit as st

def apply_custom_css():
    if "theme" not in st.session_state:
        st.session_state.theme = "light"
        
    theme = st.session_state.theme
    
    # ------------------
    # COMMON CSS & ANIMATIONS (Applies to both)
    # ------------------
    common_css = """
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=Inter:wght@300;400;500;600&display=swap');

    /* Base CSS Reset */
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif !important;
        -webkit-font-smoothing: antialiased;
    }

    /* Universal Animations */
    @keyframes fluidMove {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    @keyframes blobSpin {
        from { transform: rotate(0deg) scale(1); }
        50% { transform: rotate(180deg) scale(1.2); }
        to { transform: rotate(360deg) scale(1); }
    }
    
    @keyframes blobWobble {
        0% { transform: translate(0, 0) scale(1); }
        33% { transform: translate(30px, -50px) scale(1.1); }
        66% { transform: translate(-20px, 20px) scale(0.9); }
        100% { transform: translate(0, 0) scale(1); }
    }
    
    @keyframes clickPulseCore {
        0% { box-shadow: 0 0 0 0 rgba(168, 85, 247, 0.7); transform: scale(0.95); }
        100% { box-shadow: 0 0 0 25px rgba(168, 85, 247, 0); transform: scale(1); }
    }
    
    @keyframes floatUp {
        0% { transform: translateY(0px); box-shadow: 0 4px 6px rgba(0,0,0,0.02); }
        100% { transform: translateY(-8px); box-shadow: 0 20px 25px -5px rgba(0,0,0,0.1), 0 10px 10px -5px rgba(0,0,0,0.04); }
    }

    @keyframes popIn {
        0% { opacity: 0; transform: scale(0.95) translateY(10px); }
        100% { opacity: 1; transform: scale(1) translateY(0); }
    }
    
    @keyframes slideUp {
        0% { opacity: 0; transform: translateY(20px); }
        100% { opacity: 1; transform: translateY(0); }
    }
    
    @keyframes abstractFlow {
        0% { transform: scale(1) translate(0, 0) rotate(0deg); }
        50% { transform: scale(1.1) translate(3vw, 3vh) rotate(5deg); }
        100% { transform: scale(1.05) translate(-2vw, -2vh) rotate(-2deg); }
    }

    /* Apply animations to core structures */
    .premium-card, .login-container {
        animation: popIn 0.5s cubic-bezier(0.16, 1, 0.3, 1) forwards;
    }
    
    .main-title, .subtitle {
        animation: slideUp 0.6s cubic-bezier(0.16, 1, 0.3, 1) forwards;
    }

    header[data-testid="stHeader"] { background: transparent !important; }
    #MainMenu, footer { visibility: hidden !important; display: none !important; }
    div[data-testid="stSidebarCollapsedControl"], div[data-testid="stSidebar"] { display: none !important; }
    
    /* Interactive Button Mechanics (Applies to all button types) */
    div.stButton > button,
    div.stDownloadButton > button,
    div[data-testid="stFormSubmitButton"] > button {
        background-color: #FFFFFF !important;
        color: #000000 !important;
        border: none !important;
        border-radius: 100px !important;
        padding: 0.8rem 2.5rem !important;
        font-size: 1.05rem !important;
        font-weight: 600 !important;
        font-family: 'Inter', sans-serif !important;
        width: 100% !important;
        height: 3.5rem !important;
        transition: all 0.3s cubic-bezier(0.34, 1.56, 0.64, 1) !important;
        margin-top: 1rem !important;
        position: relative;
        overflow: hidden;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1) !important;
    }
    
    div.stButton > button:hover,
    div.stDownloadButton > button:hover,
    div[data-testid="stFormSubmitButton"] > button:hover {
        background-color: #F8F9FA !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 10px 15px -3px rgba(0,0,0,0.15) !important;
    }
    
    /* The Flashy Click Shockwave */
    div.stButton > button:active,
    div.stDownloadButton > button:active,
    div[data-testid="stFormSubmitButton"] > button:active {
        transform: scale(0.92) !important;
        animation: clickPulseCore 0.4s ease-out !important;
    }
    
    /* Domain card interactivity */
    .domain-card {
        transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1) !important;
    }
    .domain-card:hover {
        transform: translateY(-8px) scale(1.02) !important;
        border-color: #3B82F6 !important;
    }
    """

    if theme == "light":
        theme_css = """
        /* LIGHT THEME: Vibrant Fluid Glassmorphism */
        .stApp {
            background-color: #Fdfbfb !important;
            /* Bright flowing meshes */
            background-image: 
                radial-gradient(at 0% 0%, hsla(253,16%,7%,0) 0, transparent 50%), 
                radial-gradient(at 50% 0%, hsla(225,39%,30%,0) 0, transparent 50%), 
                radial-gradient(at 100% 0%, hsla(339,49%,30%,0) 0, transparent 50%);
            overflow: hidden;
        }
        
        div[data-testid="stAppViewContainer"] {
            background: transparent !important;
            color: #000000 !important;
        }
        
        /* Bright CSS Blobs */
        div[data-testid="stAppViewContainer"]::before {
            content: '';
            position: fixed;
            top: -20vh; left: -10vw;
            width: 70vw; height: 70vw;
            background: radial-gradient(circle, #ff007f 0%, rgba(255,0,127,0) 70%);
            pointer-events: none; z-index: -1;
            filter: blur(80px);
            opacity: 0.15;
            animation: blobWobble 15s infinite alternate ease-in-out;
        }

        div[data-testid="stAppViewContainer"]::after {
            content: '';
            position: fixed;
            bottom: -30vh; right: -10vw;
            width: 80vw; height: 80vw;
            background: radial-gradient(circle, #00d2ff 0%, #3a7bd5 40%, rgba(58,123,213,0) 70%);
            pointer-events: none; z-index: -1;
            filter: blur(100px);
            opacity: 0.2;
            animation: blobSpin 25s infinite linear;
        }
        
        /* Force Black Text Everywhere in Light Mode */
        h1, h2, h3, h4, h5, h6, p, span, div, label, li {
            color: #000000 !important;
        }

        /* Fix Inputs / Textareas / Toasts for Light Mode Contrast */
        .stTextInput input, .stTextArea textarea {
            background-color: #FFFFFF !important;
            color: #000000 !important;
            border: 1px solid #E5E7EB !important;
        }
        
        div[data-testid="stToast"] {
            background-color: #FFFFFF !important;
            box-shadow: 0 4px 12px rgba(0,0,0,0.1) !important;
            border-left: 4px solid #3B82F6 !important;
        }

        h1.main-title { font-family: 'Space Grotesk', sans-serif !important; }
        
        .premium-card {
            background: #FFFFFF !important;
            border: 1px solid #E5E7EB !important;
            border-radius: 24px !important;
            padding: 2.5rem !important;
            box-shadow: 0 10px 25px -5px rgba(0,0,0,0.05) !important;
            position: relative; z-index: 2;
        }
        
        .premium-card, .premium-card p, .premium-card li, .premium-card span { color: #111827 !important; }
        
        /* Domain cards in dashboard */
        .domain-card {
            background: #FFFFFF !important;
            border: 1px solid #E5E7EB !important;
            border-radius: 16px !important;
            padding: 1.5rem !important;
            text-align: center !important;
            box-shadow: 0 4px 6px rgba(0,0,0,0.02) !important;
        }
        .domain-card h4 { color: #111827 !important; }
        .domain-card p { color: #6B7280 !important; }

        .stTextArea label, .stTextInput label { color: #111827 !important; font-weight: 600 !important; }
        .stTextInput input, .stTextArea textarea {
            background: #F9FAFB !important; border: 1px solid #D1D5DB !important; color: #111827 !important; border-radius: 12px !important;
        }
        .stTextInput input:focus, .stTextArea textarea:focus { border-color: #3b82f6 !important; background: #FFFFFF !important; box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1) !important; }

        div.stButton > button { background: #000000 !important; }
        div.stButton > button p { color: #FFFFFF !important; }
        div.stButton > button:hover { background: #1F2937 !important; box-shadow: 0 8px 15px rgba(0,0,0,0.1) !important; transform: translateY(-2px); }

        .stMarkdown h3 { color: #000000 !important; font-family: 'Space Grotesk', sans-serif !important; font-weight: 700 !important; }
        .stMarkdown h4 { color: #374151 !important; font-weight: 600 !important; }
        button[data-baseweb="tab"] p { color: #6B7280 !important; }
        button[aria-selected="true"] p { color: #111827 !important; }
        """
    else: # Dark Theme
        theme_css = """
        /* DARK THEME: Deep Cyber Aurora */
        .stApp {
            background-color: #0a0a0f !important;
            overflow: hidden;
        }
        
        div[data-testid="stAppViewContainer"] {
            background: transparent !important;
            color: #FFFFFF !important;
        }
        
        /* Intense Dark Space Blobs */
        div[data-testid="stAppViewContainer"]::before {
            content: '';
            position: fixed;
            top: -30vh; left: -20vw;
            width: 90vw; height: 90vw;
            background: radial-gradient(circle, #7928ca 0%, rgba(121,40,202,0) 70%);
            pointer-events: none; z-index: -1;
            filter: blur(120px);
            opacity: 0.4;
            animation: blobSpin 30s infinite reverse linear;
            mix-blend-mode: screen;
        }

        div[data-testid="stAppViewContainer"]::after {
            content: '';
            position: fixed;
            bottom: -20vh; right: -20vw;
            width: 70vw; height: 70vw;
            background: radial-gradient(circle, #ff0080 0%, rgba(255,0,128,0) 70%);
            pointer-events: none; z-index: -1;
            filter: blur(100px);
            opacity: 0.3;
            animation: blobWobble 20s infinite alternate ease-in-out;
            mix-blend-mode: screen;
        }
        
        /* Force White Text Everywhere in Dark Mode */
        h1, h2, h3, h4, h5, h6, p, span, div, label, li {
            color: #FFFFFF !important;
        }

        /* Fix Inputs / Textareas / Toasts for Dark Mode Contrast */
        .stTextInput input, .stTextArea textarea {
            background-color: #111118 !important;
            color: #FFFFFF !important;
            border: 1px solid #333340 !important;
        }
        
        div[data-testid="stToast"] {
            background-color: #111118 !important;
            box-shadow: 0 4px 12px rgba(0,0,0,0.5) !important;
            border: 1px solid #333340 !important;
            border-left: 4px solid #06B6D4 !important;
        }

        h1.main-title { 
            font-family: 'Space Grotesk', sans-serif !important; 
            background: linear-gradient(100deg, #FFFFFF 0%, #A0AAB2 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        p.subtitle { color: #A0AAB2 !important; }

        .premium-card {
            background: rgba(255, 255, 255, 0.02) !important;
            backdrop-filter: blur(32px) !important; -webkit-backdrop-filter: blur(32px) !important;
            border: 1px solid rgba(255, 255, 255, 0.05) !important;
            border-radius: 32px !important;
            padding: 2.5rem !important;
            box-shadow: 0 20px 40px rgba(0,0,0,0.5) !important;
            position: relative; z-index: 2;
        }
        
        /* Dark mode spectrum border */
        .premium-card::before {
            content: ''; position: absolute; top: 0; left: 0; right: 0; height: 2px;
            background: linear-gradient(90deg, #A855F7, #3B82F6, #06B6D4);
            border-radius: 32px 32px 0 0; opacity: 0.9;
        }
        
        .premium-card, .premium-card p, .premium-card li, .premium-card span { color: #CBD5E1 !important; }
        
        /* Domain cards in dashboard */
        .domain-card {
            background: rgba(255,255,255,0.03) !important;
            border: 1px solid rgba(255,255,255,0.08) !important;
            border-radius: 16px !important;
            padding: 1.5rem !important;
            text-align: center !important;
            box-shadow: 0 4px 15px rgba(0,0,0,0.2) !important;
        }
        .domain-card h4 { color: #FFFFFF !important; }
        .domain-card p { color: #9CA3AF !important; }

        .stTextArea label, .stTextInput label { color: #A0AAB2 !important; font-weight: 500 !important; }
        .stTextInput input, .stTextArea textarea {
            background: rgba(255,255,255,0.03) !important; border: 1px solid rgba(255,255,255,0.1) !important; color: #FFFFFF !important; border-radius: 12px !important;
        }
        .stTextInput input:focus, .stTextArea textarea:focus { border-color: #3B82F6 !important; background: rgba(255,255,255,0.06) !important; box-shadow: 0 0 15px rgba(59, 130, 246, 0.3) !important; }

        div.stButton > button { background: linear-gradient(90deg, #A855F7, #3B82F6) !important; }
        div.stButton > button p { color: #FFFFFF !important; }
        div.stButton > button:hover { background: linear-gradient(90deg, #B567F8, #4D8DF6) !important; box-shadow: 0 10px 25px rgba(59, 130, 246, 0.4) !important; transform: translateY(-2px); }

        .stMarkdown h3 { color: #FFFFFF !important; font-family: 'Space Grotesk', sans-serif !important; font-weight: 700 !important; }
        .stMarkdown h4 { color: #9CA3AF !important; font-weight: 600 !important; }
        button[data-baseweb="tab"] p { color: #6B7280 !important; }
        button[aria-selected="true"] p { color: #FFFFFF !important; }
        """

    st.markdown(f"<style>{common_css}\n{theme_css}</style>", unsafe_allow_html=True)

def render_footer():
    st.markdown("<div style='text-align: center; color: #6B7280; margin-top: 5rem; padding-top: 2rem; font-family: Inter; font-size: 0.85rem; letter-spacing: 1px; animation: popIn 1s ease forwards;'>BUILT FOR HACKATHON 🚀</div>", unsafe_allow_html=True)
