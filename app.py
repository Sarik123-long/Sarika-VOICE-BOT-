import streamlit as st
from openai import OpenAI
from gtts import gTTS
from io import BytesIO
import tempfile

# Streamlit page settings
st.set_page_config(page_title="AI VoiceBot", page_icon="🎤")
st.title("🎤 AI VoiceBot Demo")
st.write("Upload a voice message and get an AI response with audio.")

# Initialize OpenAI client (use environment variable for API key)
client = OpenAI(api_key="YOUR_OPENAI_API_KEY")  # Preconfigure key for deployment

# Upload voice input
voice_file = st.file_uploader("Upload your voice file (mp3/wav)", type=["mp3", "wav"])

if voice_file:
    # Save uploaded file temporarily
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        tmp.write(voice_file.read())
        tmp_path = tmp.name

    st.audio(tmp_path, format="audio/wav")

    # Transcribe audio
    with open(tmp_path, "rb") as audio:
        transcription = client.audio.transcriptions.create(
            model="whisper-1",
            file=audio
        )
    user_text = transcription.text
    st.text_area("You said:", value=user_text, height=100)

    # Generate AI response
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "user", "content": user_text}],
        max_tokens=200
    )
    bot_text = response.choices[0].message.content
    st.text_area("AI Response:", value=bot_text, height=100)

    # Convert response to audio
    tts = gTTS(bot_text)
    audio_bytes = BytesIO()
    tts.write_to_fp(audio_bytes)
    st.audio(audio_bytes.getvalue(), format="audio/mp3")
