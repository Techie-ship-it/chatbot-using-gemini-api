import streamlit as st
import os
from dotenv import load_dotenv
import google.generativeai as genai
import speech_recognition as sr

# Load .env
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Load Gemini Model
model = genai.GenerativeModel("gemini-2.0-flash")
chat = model.start_chat(history=[])

# Gemini Chat function
def get_gemini_response(question):
    response = chat.send_message(question, stream=True)
    return response

# Live voice input function
def recognize_speech_from_mic():
    recognizer = sr.Recognizer()
    mic = sr.Microphone()
    with mic as source:
        st.info("🎤 Speak now...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source, timeout=5)
    try:
        text = recognizer.recognize_google(audio)
        return text
    except sr.UnknownValueError:
        return "Sorry, could not understand."
    except sr.RequestError:
        return "API request error."

# Streamlit UI
st.set_page_config(page_title="Real-time Gemini Voice/Text Bot")
st.title("🎙️ Gemini Voice + Text Chatbot")

# Chat mode
input_mode = st.radio("Choose input mode:", ["Text", "Voice (Real-time)"])

user_input = ""

if input_mode == "Text":
    user_input = st.text_input("Type your message:")
    ask_button = st.button("Ask")
elif input_mode == "Voice (Real-time)":
    if st.button("🎤 Start Listening"):
        user_input = recognize_speech_from_mic()
        st.success(f"Recognized: {user_input}")
        ask_button = True
    else:
        ask_button = False

# Response Section
if ask_button and user_input.strip() != "":
    st.subheader("🤖 Gemini says:")
    response = get_gemini_response(user_input)
    for chunk in response:
        st.write(chunk.text)

    # Show full history
    st.subheader("🧠 Chat History")
    for msg in chat.history:
        st.markdown(f"**{msg.role.title()}:** {msg.parts[0].text}")

        #streamlit run realtime_voice_text_chat.py
