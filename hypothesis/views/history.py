import streamlit as st
from utils.ui import apply_custom_css, render_footer
from utils.history import get_user_history

def show_history_page():
    apply_custom_css()
    
    if st.button("⬅️ Back to Dashboard"):
        st.session_state.current_page = "Dashboard"
        st.rerun()
        
    st.markdown("<h1 class='main-title'>📚 Research History</h1>", unsafe_allow_html=True)
    st.markdown("<p class='subtitle'>Review your previously generated hypotheses and data inferences.</p>", unsafe_allow_html=True)
    
    history_records = get_user_history(st.session_state.username)
    
    if not history_records:
        st.info("You haven't generated any hypotheses yet. Head over to one of the Domain pages to get started!")
    else:
        # Display the history in neat expanding cards
        for idx, record in enumerate(reversed(history_records)):
            with st.expander(f"🕰️ {record['timestamp']} - {record['domain']}"):
                st.markdown("#### Initial Research Data")
                st.markdown(f"> *{record['input_data']}*")
                st.markdown("#### Generated Output")
                st.markdown(record['result'])
                
    render_footer()
