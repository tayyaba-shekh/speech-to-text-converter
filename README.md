# 🎙️ Speech to Text Converter

A simple app that converts spoken words into written text.
You can speak into the microphone or upload an audio file, and the text appears on the screen.

Made for the **AI Career for Women (AICW) – Engineer Spoke** project.

**Team:** Munazza Kittur, Ruman Malapur, Tayyaba Shekh
**Guide:** Ejaz Ahmed Qazi

## How it works

The app works in four stages:

1. **Speech Input** – record with the microphone or upload an audio file
2. **Audio Processing** – the app reads the audio and gets it ready
3. **Speech Recognition** – a speech recognition model finds the spoken words
4. **Text Output** – the words are shown as text, and you can download them as a `.txt` file

## Features

- Record speech from the microphone (inside the browser)
- Upload audio files (WAV, FLAC, AIFF)
- Choose the language (English, Hindi, Kannada, Marathi, Urdu)
- Edit the text and download it
- Clear the old recording and start a new one without reopening the app
- See earlier results and delete any of them

## Built with

- Python
- [Streamlit](https://streamlit.io/) (for the web page)
- [SpeechRecognition](https://pypi.org/project/SpeechRecognition/) (for converting speech to text)

## How to run

1. Install Python 3.9 or newer.
2. Open a terminal in this folder and create a virtual environment:

   ```
   python -m venv venv
   ```

3. Turn it on:

   - Windows: `venv\Scripts\activate`
   - Mac / Linux: `source venv/bin/activate`

4. Install the libraries:

   ```
   pip install -r requirements.txt
   ```

5. Start the app:

   ```
   streamlit run app.py
   ```

The app opens in your browser. Allow microphone access when the browser asks.

> **Note:** An internet connection is needed, because the recognition is done by an online service.


## Future work

- Better accuracy in noisy places
- Punctuation and paragraph formatting
- Longer audio recordings
- An offline version

## you can access the website throgh this link:-
https://speech-to-text-aicw.streamlit.app/ 
