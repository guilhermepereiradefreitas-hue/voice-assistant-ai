import sounddevice as sd
import soundfile as sf
import numpy as np
import os

class Recorder:
    def __init__(self, samplerate=16000, channels=1):
        self.samplerate = samplerate
        self.channels = channels
        self.recording = None

    def record(self, duration=5, filename="temp_audio.wav"):
        print(f"Recording for {duration} seconds...")
        self.recording = sd.rec(int(duration * self.samplerate), 
                                 samplerate=self.samplerate, 
                                 channels=self.channels)
        sd.wait()
        sf.write(filename, self.recording, self.samplerate)
        print(f"Recording saved to {filename}")
        return filename

if __name__ == "__main__":
    rec = Recorder()
    rec.record(duration=3)
