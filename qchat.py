from dotenv import load_dotenv
import streamlit as st
import os
import google.generativeai as genai

# Load environment variables from .env file
load_dotenv()

# Configure Gemini API key (you can also use os.getenv if storing in .env)
genai.configure(api_key="AIzaSyBYqYfvfTgdix95Nmv1HumhhXJjd27L9bU")

# Initialize Gemini model and chat
model = genai.GenerativeModel("gemini-2.0-flash")
chat = model.start_chat(history=[])

# Function to get response from Gemini
def get_gemini_response(question):
    response = chat.send_message(question, stream=True)
    return response

# Streamlit UI setup
st.set_page_config(page_title="Q&A Chatbot")
st.header("Gemini LLM Application")

# Initialize chat history
if 'chat_history' not in st.session_state:
    st.session_state["chat_history"] = []

# Input and button
input_text = st.text_input("Input", key="input")
submit = st.button("Ask the Question")

# Handle submission
if submit and input_text:
    response = get_gemini_response(input_text)
    st.session_state['chat_history'].append(("You", input_text))

    st.subheader("Your response is")
    for chunk in response:
        st.write(chunk.text)
        st.session_state['chat_history'].append(("Bot", chunk.text))

# Display chat history
if st.session_state["chat_history"]:
    st.subheader("Chat History:")
    for role, text in st.session_state["chat_history"]:
        st.write(f"{role}: {text}")