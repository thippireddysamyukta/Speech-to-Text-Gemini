# 🎤 Speech-to-Text with Gemini

A simple, browser-based **Speech-to-Text** web application built with **Google Gemini (`gemini-2.5-flash`)** and **Gradio**. Record audio directly through your microphone and convert it into accurately punctuated, verbatim text.

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Workflow](#workflow)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation & Setup](#installation--setup)
- [Usage](#usage)
- [Configuration Notes](#configuration-notes)
- [Future Improvements](#future-improvements)

---

## Overview

**Speech-to-Text-Gemini** demonstrates how to build an end-to-end voice transcription interface using Google's `google-genai` SDK and Gradio in just a few dozen lines of Python. It uploads recorded microphone audio to Gemini and requests an exact word-for-word transcript with punctuation—avoiding unwanted summarization.

## Features

- **Direct Microphone Input:** Record speech inside the web app with no extra audio software needed.
- **Exact Verbatim Transcription:** Uses `gemini-2.5-flash` instructed strictly to transcribe as spoken and include punctuation.
- **Missing Audio Handling:** Checks for empty input and returns `"Please record some audio."` when no recording is present.
- **Interactive Gradio UI:** Clean layout with audio recorder, **Transcribe** button, and multi-line transcript output box.

## Tech Stack

| Layer | Technology |
| --- | --- |
| Language | Python |
| AI / Speech Model | Google Gemini API (`google-genai`, `gemini-2.5-flash`) |
| Frontend / UI | Gradio (`gr.Blocks`) |

## Workflow

```text
Microphone Recording (Gradio)
        │
        ▼
Temporary Audio Filepath
        │
        ▼
client.files.upload(file=audio_path)
        │
        ▼
Gemini 2.5 Flash (generate_content)
        │
        ▼
Verbatim Punctuated Transcript (Textbox)
```

## Project Structure

```text
Speech-to-Text-Gemini/
├── README.md            # Project documentation
└── speech_to_text.py    # Gradio interface and Gemini transcription function
```

## Prerequisites

- Python 3.9+
- A **Google Gemini API key**
- A microphone enabled in your browser

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/thippireddysamyukta/Speech-to-Text-Gemini.git
   cd Speech-to-Text-Gemini
   ```

2. **(Optional) Set up a virtual environment:**
   ```bash
   python -m venv .venv
   # Windows (PowerShell)
   .venv\Scripts\Activate.ps1
   # macOS / Linux
   source .venv/bin/activate
   ```

3. **Install required packages:**
   ```bash
   pip install gradio google-genai
   ```

4. **Add your API key:**
   In `speech_to_text.py`, replace the placeholder string in:
   ```python
   client = genai.Client(api_key="GEMINI-API-KEY")
   ```
   *(Best practice: load the key from an environment variable using `os.getenv("GEMINI_API_KEY")` to avoid exposing secrets.)*

## Usage

Start the Gradio server:

```bash
python speech_to_text.py
```

1. Open the local URL printed in the terminal (usually `http://127.0.0.1:7860`).
2. Click the microphone button and speak clearly.
3. Click **Transcribe**.
4. View the generated transcript in the **Transcript** field.

## Configuration Notes

- `speech_to_text.py` currently uses the placeholder `"GEMINI-API-KEY"` in `genai.Client(...)`. Replace it with a valid key before running.
- There is no `requirements.txt` in this repository; install `gradio` and `google-genai` directly using `pip`.

## Future Improvements

- Allow uploading existing audio files alongside live recording.
- Add copy/download options for transcripts.
- Add multi-language transcription support and optional translation mode.
- Read API credentials from environment variables via `os.getenv`.
