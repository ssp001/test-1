#%%
import streamlit as st
import requests

st.set_page_config(page_title="Medical Chatbot", page_icon="💊", layout="centered")

st.title("💊 Medical Chatbot")
st.write("Describe your symptoms and get basic medical advice.")

# Keep chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display past messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
if user_input := st.chat_input("Type your message..."):
    # Show user message
    st.chat_message("user").markdown(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    try:
        # Send to FastAPI backend
        response = requests.post("http://127.0.0.1:8000/Home", json={"Query": user_input})
        bot_reply = response.json()

    except Exception as e:
        bot_reply = f"⚠️ Error: {e}"

    # Show bot reply
    with st.chat_message("assistant"):
        st.markdown(bot_reply)

    st.session_state.messages.append({"role": "assistant", "content": bot_reply})




# %%
