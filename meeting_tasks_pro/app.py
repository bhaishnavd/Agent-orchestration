from datetime import date

import streamlit as st

import core.config  # noqa: F401  (loads .env first)
from services.speech import transcribe
from services.storage import load_meetings, save_meeting
from ui.board import show_board
from workflow.graph import build_graph

st.title("Meeting to Tasks Pro")
new_tab, history_tab = st.tabs(["New meeting", "History"])

with new_tab:
    audio = st.file_uploader("Recording", type=["mp3", "m4a", "wav"])
    text = st.text_area("...or paste the transcript")
    today = st.date_input("Meeting date", date.today())
    if st.button("Create tasks") and (audio or text):
        try:
            if not text:
                text = transcribe(audio.name, audio.getvalue())
            st.session_state.result = build_graph().invoke(
                {"transcript": text, "today": today})
            st.session_state.day = str(today)
        except Exception as e:
            st.error(f"Something went wrong: {e}")
    if "result" in st.session_state:
        tasks = show_board(st.session_state.result)
        if st.button("Save meeting"):
            save_meeting(st.session_state.day, st.session_state.result["summary"], tasks)
            st.success("Saved")

with history_tab:
    for meeting in load_meetings():
        with st.expander(f"{meeting['day']}: {meeting['summary'][:60]}"):
            st.dataframe(meeting["tasks"])
