import csv
import io

import streamlit as st


def to_csv(tasks: list) -> str:
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=["task", "owner", "deadline", "priority", "quote"])
    writer.writeheader()
    writer.writerows(tasks)
    return out.getvalue()


def show_board(result: dict) -> list:
    st.write(result["summary"])
    for error in result["errors"]:
        st.warning(error)
    if not result["tasks"]:
        st.info("No action items found.")
        return []
    tasks = st.data_editor(result["tasks"])
    st.download_button("Download CSV", to_csv(tasks), "tasks.csv", "text/csv")
    return tasks
