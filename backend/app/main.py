from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from app.config import settings
from app.services.recorder import Recorder
from app.services.stt_whisper import STTWhisper
from app.services.chatgpt import ChatGPT
from app.services.tts import TTS
import os

app = FastAPI(title="Voice Assistant AI API")

# Initialize services
recorder = Recorder()
stt = STTWhisper()
chat = ChatGPT()
tts = TTS()

@app.get("/")
async def root():
    return {"message": "Voice Assistant AI is running"}

@app.post("/assistant/process-voice")
async def process_voice(duration: int = 5):
    """Record, transcribe, chat, and generate speech."""
    try:
        # 1. Record
        audio_file = recorder.record(duration=duration)
        
        # 2. Transcribe
        text = stt.transcribe(audio_file)
        
        # 3. Chat
        response_text = chat.ask(text)
        
        # 4. TTS
        speech_file = tts.speak(response_text)
        
        return {
            "user_text": text,
            "assistant_text": response_text,
            "audio_url": "/assistant/audio-response"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/assistant/audio-response")
async def get_audio_response():
    if os.path.exists("response.mp3"):
        return FileResponse("response.mp3", media_type="audio/mpeg")
    raise HTTPException(status_code=404, detail="Audio response not found")
