# Speech-to-Text-Gemini
# 🎤 Speech to Text (Gemini)

An audio transcription tool using Google Gemini and Gradio.
Records voice from your microphone and transcribes it exactly as spoken, including punctuation.

## Features
- Record audio directly from microphone
- Accurate transcription using Gemini
- Preserves punctuation, no summarization
- Simple Gradio web interface

## Tech Stack
- Python
- Google Gemini API (gemini-2.5-flash)
- Gradio

## Setup
```bash
pip install -r requirements.txt
```
Set your Gemini API key in the `client = genai.Client(api_key="YOUR_KEY")` line, or better, use an environment variable:
```python
import os
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
```

## Usage
```bash
python speech_to_text.py
```
Click record, speak, then click "Transcribe" to get the text.

## License
MIT
