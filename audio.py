import streamlit as st
import speech_recognition as sr

# Function to perform speech-to-text on uploaded audio file
def speech_to_text_from_file(file, language='en'):
    recognizer = sr.Recognizer()
    
    try:
        # Load the uploaded audio file
        with sr.AudioFile(file) as source:
            st.write("Processing the audio file...")
            audio = recognizer.record(source)
        
        # Recognize the audio using Google Web Speech API
        st.write("Recognizing...")
        text = recognizer.recognize_google(audio, language=language)
        st.success(f"Text from audio: {text}")
    
    except sr.UnknownValueError:
        st.error("Sorry, could not understand the audio.")
    except sr.RequestError as e:
        st.error(f"Error: {e}")

# Function to get language choice
def choose_language():
    lang_choice = st.selectbox("Choose a language:", ["English", "Spanish", "French"], index=0)
    if lang_choice == "English":
        return 'en'
    elif lang_choice == "Spanish":
        return 'es'
    elif lang_choice == "French":
        return 'fr'
    return 'en'  # default to English

# Streamlit interface
st.title("Speech to Text App")

# File uploader
uploaded_file = st.file_uploader("Upload an audio file", type=["wav", "flac", "mp3", "aiff"])

# Language selection
language = choose_language()

# Process file if uploaded
if uploaded_file is not None:
    st.write(f"Selected Language: {language}")
    speech_to_text_from_file(uploaded_file, language)
else:
    st.info("Please upload an audio file to proceed.")
