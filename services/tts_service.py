import requests
import os
from dotenv import load_dotenv

load_dotenv()
MURF_API_KEY = os.getenv("MURF_API_KEY")

def generate_voice(text: str) -> str:
    headers = {"api-key": MURF_API_KEY, "Content-Type": "application/json"}
    payload = {"voiceId": "en-US-miles", "text": text}

    res = requests.post(
        "https://api.murf.ai/v1/speech/generate",
        json=payload,
        headers=headers,
        timeout=10
    )

    if res.status_code == 200:
        return res.json().get("audioFile")
    else:
        raise ValueError(res.text)
