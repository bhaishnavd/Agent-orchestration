from langgraph.graph import END, START, StateGraph

from agents.checker import check
from agents.extractor import extract
from agents.summarizer import summarize
from core.config import MAX_TRIES
from core.models import State


def next_step(state: State):
    return "extract" if state["errors"] and state["tries"] < MAX_TRIES else "summarize"


def build_graph():
    graph = StateGraph(State)
    graph.add_node("extract", extract)
    graph.add_node("check", check)
    graph.add_node("summarize", summarize)
    graph.add_edge(START, "extract")
    graph.add_edge("extract", "check")
    graph.add_conditional_edges("check", next_step, ["extract", "summarize"])
    graph.add_edge("summarize", END)
    return graph.compile()
