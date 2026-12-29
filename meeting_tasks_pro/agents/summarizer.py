from core.models import State
from services.llm import ask_for_text


def summarize(state: State):
    prompt = f"Summarize this meeting in 3 short sentences:\n{state['transcript']}"
    return {"summary": ask_for_text(prompt)}
