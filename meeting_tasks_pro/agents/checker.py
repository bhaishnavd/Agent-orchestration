from datetime import date

from core.models import State


def check(state: State):
    errors = []
    for t in state["tasks"]:
        if t["quote"] not in state["transcript"]:
            errors.append(f"Quote not in meeting: {t['quote']}")
        if t["deadline"] != "None":
            try:
                if date.fromisoformat(t["deadline"]) < state["today"]:
                    errors.append(f"Deadline before meeting: {t['deadline']}")
            except ValueError:
                errors.append(f"Bad date: {t['deadline']}")
    return {"errors": errors}
