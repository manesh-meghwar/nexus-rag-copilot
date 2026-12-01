import streamlit as st
from src.rag_chain import get_rag_response

st.set_page_config(page_title="Nexus HR Copilot", page_icon="🏢")

st.title("🏢 Nexus Tech HR Copilot")
st.caption("Ask me anything about company policies, holidays, or benefits!")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Example: How many PTO days do I get after 3 years?"):
    # Display user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate and display assistant response
    with st.chat_message("assistant"):
        with st.spinner("Searching handbook..."):
            response = get_rag_response(prompt)
            st.markdown(response)
    
    st.session_state.messages.append({"role": "assistant", "content": response})