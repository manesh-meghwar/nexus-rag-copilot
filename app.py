import streamlit as st
from src.rag_chain import get_rag_response

# 1. Updated page title and icon
st.set_page_config(page_title="Nexus Knowledge Copilot", page_icon="🤖", layout="centered")

# 2. Updated main title and caption
st.title("🤖 Nexus Knowledge Copilot")
st.caption("Ask me anything about company policies, holidays, or Manesh's Resume!")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Create the columns for the chat history
col1, col2, col3 = st.columns([1, 4, 1])

# Display chat history inside the center column
with col2:
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"], unsafe_allow_html=True)

# The Chat Input MUST be outside the columns to stick to the bottom!
if prompt := st.chat_input("Example: How many PTO days do I get after 3 years?"):
    
    # Save user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Re-render the history inside the column (including the new user message)
    with col2:
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            # 3. Updated spinner text
            with st.spinner("Searching documents..."):
                
                # 1. Format the history for LangChain
                langchain_history = []
                for msg in st.session_state.messages[:-1]: # Exclude the current prompt
                    role = "human" if msg["role"] == "user" else "ai"
                    langchain_history.append((role, msg["content"]))

                # 2. Pass the history to the function
                response = get_rag_response(prompt, chat_history=langchain_history)

                st.markdown(response, unsafe_allow_html=True)
    
    # Save assistant response
    st.session_state.messages.append({"role": "assistant", "content": response})
    
    # 4. Force Streamlit to refresh the page so the input box stays at the bottom
    st.rerun()