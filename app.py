"""
Speech to Text Converter
------------------------
A simple Streamlit app that converts speech into text.

The work is done in four stages (same as in our report):
    1. Speech Input        - record with the microphone OR upload an audio file
    2. Audio Processing    - read the audio and get it ready
    3. Speech Recognition  - a speech recognition model finds the spoken words
    4. Text Output         - show the text on the screen (and let the user download it)
"""

import io

import speech_recognition as sr
import streamlit as st

# ---------------------------------------------------------------
# Languages the user can choose (name shown on screen -> language code)
# ---------------------------------------------------------------
LANGUAGES = {
    "English (India)": "en-IN",
    "English (US)": "en-US",
    "Hindi": "hi-IN",
    "Kannada": "kn-IN",
    "Marathi": "mr-IN",
    "Urdu": "ur-IN",
}


def transcribe(audio_bytes: bytes, language_code: str) -> str:
    """Stages 2 and 3: prepare the audio and recognize the words.

    audio_bytes   : the audio data (WAV, FLAC or AIFF)
    language_code : for example "en-IN"
    Returns the recognized text.
    """
    recognizer = sr.Recognizer()

    # Stage 2 - Audio Processing: read the audio into memory
    with sr.AudioFile(io.BytesIO(audio_bytes)) as source:
        audio_data = recognizer.record(source)

    # Stage 3 - Speech Recognition: send the audio to the recognizer
    return recognizer.recognize_google(audio_data, language=language_code)


def main():
    st.set_page_config(page_title="Speech to Text Converter", page_icon="🎙️")
    st.title("🎙️ Speech to Text Converter")
    st.write("Speak into the microphone or upload an audio file. "
             "The app will write your words as text.")

    # Memory of this browser session
    st.session_state.setdefault("text", "")      # the latest result
    st.session_state.setdefault("history", [])   # all earlier results
    st.session_state.setdefault("round", 0)      # changes when we clear (resets the input boxes)
    st.session_state.setdefault("next_id", 1)    # id for each history item
    round_no = st.session_state["round"]

    language_name = st.selectbox("Language", list(LANGUAGES.keys()))
    language_code = LANGUAGES[language_name]

    # ---------------- Stage 1: Speech Input ----------------
    tab_mic, tab_file = st.tabs(["🎤 Microphone", "📁 Audio file"])

    audio_bytes = None
    with tab_mic:
        recorded = st.audio_input("Click the microphone, speak, then click stop",
                                  key=f"mic_{round_no}")
        if recorded is not None:
            audio_bytes = recorded.getvalue()

    with tab_file:
        uploaded = st.file_uploader("Upload an audio file", type=["wav", "flac", "aiff", "aif"],
                                    key=f"file_{round_no}")
        if uploaded is not None:
            st.audio(uploaded)
            audio_bytes = uploaded.getvalue()

    # ---------------- Stages 2 and 3 ----------------
    col_convert, col_clear = st.columns(2)
    convert_clicked = col_convert.button("Convert to text", type="primary",
                                         disabled=audio_bytes is None, use_container_width=True)
    # "New recording" removes the old audio and the old text, so you can start again
    if col_clear.button("🗑️ Clear / New recording", use_container_width=True):
        st.session_state["round"] += 1
        st.session_state["text"] = ""
        st.rerun()

    if audio_bytes is None:
        st.info("Waiting for speech input...")

    if convert_clicked and audio_bytes is not None:
        try:
            with st.spinner("Processing audio and recognizing speech..."):
                text = transcribe(audio_bytes, language_code)
            st.session_state["text"] = text
            st.session_state["history"].insert(0, {
                "id": st.session_state["next_id"], "text": text, "language": language_name})
            st.session_state["next_id"] += 1
        except sr.UnknownValueError:
            st.session_state["text"] = ""
            st.warning("Sorry, I could not understand the audio. "
                       "Please speak clearly and try again.")
        except sr.RequestError:
            st.session_state["text"] = ""
            st.error("Could not reach the speech recognition service. "
                     "Please check your internet connection.")
        except Exception as error:  # for example a file that is not a real audio file
            st.session_state["text"] = ""
            st.error(f"Could not read this audio. Please use a WAV, FLAC or AIFF file. ({error})")

    # ---------------- Stage 4: Text Output ----------------
    text = st.session_state["text"]
    if text:
        st.subheader("Recognized text")
        edited = st.text_area("You can edit the text here", value=text, height=200)
        st.download_button("⬇️ Download as .txt", data=edited, file_name="speech_text.txt")

    # ---------------- Earlier results (history) ----------------
    history = st.session_state["history"]
    if history:
        st.divider()
        st.subheader(f"Earlier results ({len(history)})")
        for item in history:
            with st.container(border=True):
                st.caption(f"Language: {item['language']}")
                st.write(item["text"])
                if st.button("Delete this", key=f"del_{item['id']}"):
                    st.session_state["history"] = [h for h in history if h["id"] != item["id"]]
                    st.rerun()
        if st.button("Delete all results"):
            st.session_state["history"] = []
            st.rerun()


if __name__ == "__main__":
    main()
