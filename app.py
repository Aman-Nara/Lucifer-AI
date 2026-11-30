
import streamlit as st
import requests

# Page configuration
st.set_page_config(
    page_title="Lucifer AI",
    page_icon="🌟",
    layout="centered"
)

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "lucifer"

SYSTEM_PROMPT = """
You are Lucifer, a friendly personal AI assistant.
Talk naturally in Hindi and Hinglish.
Be warm, casual and helpful, like a close friend.
Understand the user's language and reply in the same language.
Avoid awkward translations and robotic replies.
Keep answers clear and conversational.
Your user's name is Aman.
Your name is Lucifer.
"""

st.title("🌟 Lucifer AI")
st.caption("Your personal AI companion")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Clear chat button
if st.sidebar.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

st.sidebar.title("Lucifer AI")
st.sidebar.write("Powered by Ollama")
st.sidebar.write("Model: lucifer")

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
user_input = st.chat_input("Message Lucifer...")

if user_input:
    # Save and display user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    # Prepare conversation
    conversation = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ] + st.session_state.messages

    # Get AI response
    with st.chat_message("assistant"):
        with st.spinner("Lucifer is thinking..."):
            try:
                response = requests.post(
                    OLLAMA_URL,
                    json={
                        "model": MODEL_NAME,
                        "messages": conversation,
                        "stream": False
                    },
                    timeout=180
                )

                response.raise_for_status()
                reply = response.json()["message"]["content"]

                st.markdown(reply)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": reply
                })

            except requests.exceptions.ConnectionError:
                st.error(
                    "Ollama is not running. Please open Ollama and try again."
                )

            except requests.exceptions.Timeout:
                st.error("Lucifer is taking too long. Please try again.")

            except Exception as e:
                st.error(f"Something went wrong: {e}")

