from langchain_groq import ChatGroq

from core.config import LLM_MODEL
from core.models import TaskList


def _model():
    return ChatGroq(model=LLM_MODEL, temperature=0)


def ask_for_tasks(prompt: str) -> TaskList:
    return _model().with_structured_output(TaskList, method="json_schema").invoke(prompt)


def ask_for_text(prompt: str) -> str:
    return _model().invoke(prompt).content
