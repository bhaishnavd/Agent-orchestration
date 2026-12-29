from datetime import timedelta

from core.models import State
from services.llm import ask_for_tasks


def extract(state: State):
    days = [state["today"] + timedelta(i) for i in range(15)]
    calendar = ", ".join(f"{d:%A %Y-%m-%d}" for d in days)
    prompt = f"""List the action items in this meeting.
Skip cancelled work. If work was reassigned, use the new owner.
Never guess. Copy each quote word for word.
Priority: High if urgent or blocking, Low if optional, otherwise Medium.
Calendar, starting on the meeting day: {calendar}
Meeting: {state["transcript"]}
Fix these mistakes from last time: {state.get("errors", [])}"""
    result = ask_for_tasks(prompt)
    return {"tasks": [t.model_dump() for t in result.tasks],
            "tries": state.get("tries", 0) + 1}
