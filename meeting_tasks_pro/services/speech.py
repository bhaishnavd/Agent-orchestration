from groq import Groq

from core.config import STT_MODEL


def transcribe(name: str, data: bytes) -> str:
    result = Groq().audio.transcriptions.create(file=(name, data), model=STT_MODEL)
    return result.text
