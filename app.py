import streamlit as st
from groq import Groq
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Create Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Streamlit page config
st.set_page_config(page_title="Groq Q/A Chatbot", page_icon="🤖")

st.title("🤖 Groq Q/A Chatbot")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display old messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
prompt = st.chat_input("Ask me anything...")

if prompt:
    # Add user message
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate assistant response
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""

        # Stream from Groq
        stream = client.chat.completions.create(
            model="llama-3.3-70b-versatile",  # Supported model
            messages=st.session_state.messages,
            temperature=0.7,
            stream=True,
        )

        for chunk in stream:
            content = chunk.choices[0].delta.content
            if content:
                full_response += content
                message_placeholder.markdown(full_response)

        # Save assistant response
        st.session_state.messages.append(
            {"role": "assistant", "content": full_response}
        )