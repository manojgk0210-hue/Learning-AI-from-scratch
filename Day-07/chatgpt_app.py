import ollama
import streamlit as st

st.set_page_config(page_title="My ChatGPT", page_icon="💬")
st.title("💬 My ChatGPT")

# Sidebar settings
with st.sidebar:
    st.header("Settings")
    model = st.selectbox("Model", ["llama3.2:3b", "llama3.2:1b"])
    system_prompt = st.text_area(
        "System prompt",
        "You are a helpful, friendly assistant. Answer clearly.",
        height=120,
    )
    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()

# Start with an empty history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show the past conversation
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Get a new question
user_input = st.chat_input("Ask me anything...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Build the message list: system prompt plus the whole conversation
    messages = [{"role": "system", "content": system_prompt}] + st.session_state.messages

    with st.chat_message("assistant"):
        placeholder = st.empty()
        full_reply = ""
        # Stream the reply word by word, like ChatGPT
        for chunk in ollama.chat(model=model, messages=messages, stream=True):
            full_reply += chunk["message"]["content"]
            placeholder.markdown(full_reply + "▌")
        placeholder.markdown(full_reply)

    st.session_state.messages.append({"role": "assistant", "content": full_reply})