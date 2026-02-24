from openai import OpenAI
from app.config import settings
import os

class TTS:
    def __init__(self):
        self.client = OpenAI(api_key=settings.openai_api_key)

    def speak(self, text, output_path="response.mp3"):
        response = self.client.audio.speech.create(
            model="tts-1",
            voice="alloy",
            input=text
        )
        response.stream_to_file(output_path)
        return output_path
