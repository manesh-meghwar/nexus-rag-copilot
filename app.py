import streamlit as st
from src.rag_chain import get_rag_response

st.set_page_config(page_title="Nexus HR Copilot", page_icon="🏢", layout="centered")

st.title("🏢 Nexus Tech HR Copilot")
st.caption("Ask me anything about company policies, holidays, or benefits!")

if "messages" not in st.session_state:
    st.session_state.messages = []

# 1. Create the columns for the chat history
col1, col2, col3 = st.columns([1, 4, 1])

# 2. Display chat history inside the center column
with col2:
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"], unsafe_allow_html=True)

# 3. The Chat Input MUST be outside the columns to stick to the bottom!
if prompt := st.chat_input("Example: How many PTO days do I get after 3 years?"):
    
    # Save user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Re-render the history inside the column (including the new user message)
    with col2:
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Searching handbook..."):
                response = get_rag_response(prompt)
                st.markdown(response, unsafe_allow_html=True)
    
    # Save assistant response
    st.session_state.messages.append({"role": "assistant", "content": response})
    
    # 4. Force Streamlit to refresh the page so the input box stays at the bottom
    st.rerun()