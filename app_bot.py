import streamlit as st
import requests
import time

st.set_page_config(page_title="Chatbot", layout="wide", page_icon = "🤖")

# Backend API URL
API_URL = "http://localhost:8000/chat"  # if deployed add deployed URL

# Session state for conversation
if "conversation" not in st.session_state:
    st.session_state.conversation = []  # list of dicts: {"role": "user"/"assistant", "content": "..."}

# Sidebar with clear button
with st.sidebar:
    if st.button("Clear Chat", use_container_width = True):
        st.session_state.conversation = []
        st.rerun()

st.title("🤖 Chatbot")

# Display chat history
for msg in st.session_state.conversation:
    if msg["role"] == "user":
        st.chat_message("user").markdown(msg["content"])
    else:
        st.chat_message("assistant").markdown(msg["content"])

# User input
if prompt := st.chat_input("Type your message..."):
    # Add user message
    st.session_state.conversation.append({"role": "user", "content": prompt})
    st.chat_message("user").markdown(prompt)

    # Create a placeholder for assistant reply
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        message_placeholder.markdown("⌛ Typing...")

        # Send to API
        try:
            response = requests.post(API_URL, json={"conversation": st.session_state.conversation})
            data = response.json()
            bot_reply = data.get("response", "⚠️ No response from API.")
        except Exception as e:
            bot_reply = f"⚠️ Error: {e}"

        # Character-by-character typing effect
        full_reply = ""
        for ch in bot_reply:
            full_reply += ch
            time.sleep(0.01) 
            message_placeholder.markdown(full_reply + "▌")

        # Final message
        message_placeholder.markdown(full_reply.strip())

    # Add assistant response to session state
    st.session_state.conversation.append({"role": "assistant", "content": bot_reply})
