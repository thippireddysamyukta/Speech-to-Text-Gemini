import gradio as gr
from google import genai
client = genai.Client(api_key="GEMINI-API-KEY")
def transcribe(audio_path):
    if audio_path is None:
        return "Please record some audio."
    audio_file = client.files.upload(file=audio_path)
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[
            "Transcribe this audio exactly as spoken. Do not summarize. Include punctuation.",
            audio_file,
        ],
    )
    return response.text
with gr.Blocks(title="Gemini Audio Transcription") as demo:
    gr.Markdown("# 🎤 Audio Transcription with Gemini")
    audio = gr.Audio(
        sources=["microphone"],
        type="filepath",
        label="Record Your Voice"
    )
    output = gr.Textbox(
        label="Transcript",
        lines=10
    )
    btn = gr.Button("Transcribe")
    btn.click(
        fn=transcribe,
        inputs=audio,
        outputs=output
    )
demo.launch()
