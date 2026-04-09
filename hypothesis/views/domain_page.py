import streamlit as st
import time
from utils.ui import apply_custom_css, render_footer
from utils.ai import build_hypothesis_text, extract_keywords, stream_text
from utils.history import save_to_history

def render_interactive_graph(keywords):
    """Zero-dependency HTML/JS/CSS node graph utilizing D3 conceptually via raw HTML animation points."""
    node_elements = ""
    for idx, kw in enumerate(keywords):
        node_elements += f"""
        <div class='node' style='top: {20 + (idx*15)}%; left: {15 + (idx*18)}%; animation-delay: {idx*0.2}s;'>
            <div class='core'></div>
            <span class='label'>{kw}</span>
        </div>
        """
        
    html_code = f"""
    <style>
        .graph-container {{
            width: 100%; height: 250px; background: rgba(0,0,0,0.02);
            border-radius: 16px; border: 1px solid rgba(100, 100, 100, 0.1);
            position: relative; overflow: hidden; margin-bottom: 2rem;
            animation: fadeIn 1s ease forwards;
        }}
        .node {{
            position: absolute; display: flex; flex-direction: column; align-items: center;
            animation: float 4s ease-in-out infinite alternate;
            z-index: 2;
        }}
        .core {{
            width: 12px; height: 12px; border-radius: 50%;
            background: #3B82F6; box-shadow: 0 0 15px #3B82F6, 0 0 30px #A855F7;
        }}
        .label {{
            margin-top: 8px; font-family: sans-serif; font-size: 12px; font-weight: bold;
            color: #6B7280; background: rgba(255,255,255,0.8); padding: 2px 6px; border-radius: 4px;
        }}
        .lines {{
            position: absolute; top:0; left:0; width:100%; height:100%; pointer-events:none; opacity: 0.3; z-index: 1;
        }}
        @keyframes float {{ 0% {{ transform: translateY(0px); }} 100% {{ transform: translateY(-15px); }} }}
        @keyframes fadeIn {{ 0% {{ opacity: 0; }} 100% {{ opacity: 1; }} }}
    </style>
    <div class="graph-container">
        <svg class="lines">
            <line x1="20%" y1="20%" x2="50%" y2="50%" stroke="#3B82F6" stroke-width="1.5"/>
            <line x1="50%" y1="50%" x2="70%" y2="80%" stroke="#A855F7" stroke-width="1.5"/>
            <line x1="30%" y1="80%" x2="50%" y2="50%" stroke="#3B82F6" stroke-width="1.5"/>
        </svg>
        {node_elements}
    </div>
    """
    st.components.v1.html(html_code, height=270)

def render_domain_page(domain_name, icon="🔬"):
    apply_custom_css()
    
    st.markdown("<div style='margin-bottom: 2rem;'></div>", unsafe_allow_html=True)
    
    # 2-Column Split UX
    left_col, right_col = st.columns([1, 1.2], gap="large")
    
    with left_col:
        if st.button("⬅️ Return to Command Center"):
            st.session_state.current_page = "Dashboard"
            st.rerun()
            
        st.markdown(f"<h1 class='main-title' style='margin-top: 2rem; font-size: 3rem !important;'><span style='background: linear-gradient(90deg, #A855F7, #06B6D4); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>{icon} {domain_name}</span></h1>", unsafe_allow_html=True)
        st.markdown(f"<p class='subtitle' style='font-size: 1.1rem; margin-top: 1rem;'>You are connected to the specialized {domain_name} heuristic engine.</p>", unsafe_allow_html=True)
        
        st.markdown("""
        <div style="margin-top: 2rem; padding: 1.5rem; background: rgba(120,120,120,0.05); border-radius: 16px; border-left: 4px solid #3B82F6;">
            <h4 style="margin-bottom: 0.5rem; opacity: 0.9;">Initialization Protocols</h4>
            <p style="font-size: 0.95rem; opacity: 0.7;">To achieve maximum synthesis fidelity, provide raw empirical data, disjointed observations, or specific variables you wish to test.</p>
            <br/>
            <p style="font-size: 0.9rem; opacity: 0.6;"><strong>Examples:</strong></p>
            <ul style="font-size: 0.9rem; opacity: 0.6; line-height: 1.8;">
                <li>"Paste raw dataset outputs here."</li>
                <li>"List out observational anomalies."</li>
                <li>"Provide conceptual variables to correlate."</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with right_col:
        st.markdown("<div class='premium-card' style='margin-top: 2rem;'>", unsafe_allow_html=True)
        
        user_input = st.text_area(
            "Observation & Data Input", 
            height=200, 
            placeholder="Awaiting empirical input sequence..."
        )
        
        if st.button("Initialize Synthesis Array 🚀"):
            if not user_input.strip():
                st.warning("Critical: Empty input vector detected. Please provide data.")
            else:
                st.toast("⚡ Initializing Neural Weights...")
                time.sleep(0.8)
                st.toast("🔍 Normalizing Latent Space Vectors...")
                time.sleep(0.8)
                st.toast("🧬 Synthesizing Hypothesis Matrix...")
                
                with st.spinner("Compiling Final Brief..."):
                    time.sleep(1.5)
                    keywords = extract_keywords(user_input)
                    
                st.success("Target Analysis Complete.", icon="✅")
                
                st.markdown("<hr style='opacity:0.2;'/>", unsafe_allow_html=True)
                st.markdown("<h4 style='margin-bottom: 1rem;'>Latent Keyword Topology</h4>", unsafe_allow_html=True)
                render_interactive_graph(keywords)
                
                text_outcome = build_hypothesis_text(keywords, domain_name)
                
                # Stream the hypothesis text directly to avoid React DOM breaks from unclosed divs
                st.markdown("<h4 style='margin-top: 1rem;'>Synthesized Output:</h4>", unsafe_allow_html=True)
                st.write_stream(stream_text(text_outcome))
                
                st.download_button(
                    label="⬇️ Export Executive Brief (.md)",
                    data=text_outcome,
                    file_name=f"{domain_name}_Research_Brief.md",
                    mime="text/markdown"
                )
                
                save_to_history(st.session_state.username, domain_name, user_input, text_outcome)
                
        st.markdown("</div>", unsafe_allow_html=True)
        
    render_footer()
