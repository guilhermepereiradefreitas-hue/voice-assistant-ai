from openai import OpenAI
import json
from app.config import settings

class ChatGPT:
    def __init__(self):
        self.client = OpenAI(api_key=settings.openai_api_key)
        self.history_file = settings.chat_history_file

    def _load_history(self):
        try:
            with open(self.history_file, "r") as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def _save_history(self, history):
        with open(self.history_file, "w") as f:
            json.dump(history, f, indent=2)

    def ask(self, prompt):
        history = self._load_history()
        history.append({"role": "user", "content": prompt})

        response = self.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=history
        )

        answer = response.choices[0].message.content
        history.append({"role": "assistant", "content": answer})
        self._save_history(history)
        
        return answer
