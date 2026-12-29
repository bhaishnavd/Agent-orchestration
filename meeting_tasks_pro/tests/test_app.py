from datetime import date

from agents.checker import check
from services.storage import load_meetings, save_meeting


def make(quote, deadline):
    return {"transcript": "Ravi will send the report.", "today": date(2026, 12, 29),
            "tasks": [{"quote": quote, "deadline": deadline}]}


def test_good_task():
    assert check(make("Ravi will send the report.", "2026-12-31"))["errors"] == []


def test_bad_quote_and_date():
    assert len(check(make("Made up", "2026-01-01"))["errors"]) == 2


def test_storage(tmp_path):
    path = str(tmp_path / "t.db")
    save_meeting("2026-12-29", "Short", [], path)
    assert load_meetings(path)[0]["summary"] == "Short"
