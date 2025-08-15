from fastapi import APIRouter, UploadFile, File
from pydantic import BaseModel
from services.stt_service import transcribe_audio
from services.tts_service import generate_voice
from services.llm_service import get_llm_response
import logging

router = APIRouter()
logging.basicConfig(level=logging.INFO)

# Store chat history
chat_histories = {}
FALLBACK_AUDIO_URL = "/static/fallback.mp3"

class ChatResponse(BaseModel):
    transcription: str
    llm_response: str
    audio_url: str

@router.post("/agent/chat/{session_id}", response_model=ChatResponse)
async def agent_chat(session_id: str, file: UploadFile = File(...)):
    try:
        audio_data = await file.read()
        # STT
        transcript_text = transcribe_audio(audio_data) or ""
        if not transcript_text:
            return ChatResponse(
                transcription="",
                llm_response="I'm having trouble hearing you.",
                audio_url=FALLBACK_AUDIO_URL
            )

        # Chat history
        if session_id not in chat_histories:
            chat_histories[session_id] = []
        chat_histories[session_id].append({"role": "user", "content": transcript_text})

        # LLM
        conversation_text = "\n".join(
            f"{msg['role'].capitalize()}: {msg['content']}" for msg in chat_histories[session_id]
        )
        llm_text = get_llm_response(conversation_text)
        chat_histories[session_id].append({"role": "assistant", "content": llm_text})

        # TTS
        try:
            audio_url = generate_voice(llm_text)
        except Exception as e:
            logging.error(f"TTS Error: {e}")
            audio_url = FALLBACK_AUDIO_URL

        return ChatResponse(transcription=transcript_text, llm_response=llm_text, audio_url=audio_url)

    except Exception as e:
        logging.error(f"Agent chat error: {e}")
        return ChatResponse(
            transcription="",
            llm_response="Something went wrong. Please try again later.",
            audio_url=FALLBACK_AUDIO_URL
        )
