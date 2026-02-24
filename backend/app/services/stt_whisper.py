from openai import OpenAI
from app.config import settings

class STTWhisper:
    def __init__(self):
        self.client = OpenAI(api_key=settings.openai_api_key)

    def transcribe(self, audio_path):
        with open(audio_path, "rb") as audio_file:
            transcript = self.client.audio.transcriptions.create(
                model="whisper-1", 
                file=audio_file
            )
        return transcript.text
