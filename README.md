# Agent-orchestration
Agent workflow that turns meeting recordings or transcripts into a task board with owners and deadlines. Built with LangGraph, Groq and Streamlit.

# Meeting to Tasks
 
Turns a meeting recording or transcript into a task board with owners and deadlines.
 
## 1. Overview
 
**Problem:** action items agreed in meetings are often forgotten, or nobody is sure who owns them.
 
**Solution:** an agent workflow reads the meeting, extracts the tasks, checks each supporting quote and saves the tasks to a board.
 
**Purpose:** a learning and portfolio project showing agent orchestration with LangGraph.
 
## 2. Features
 
**Main functionality**
- Upload a recording (mp3, m4a, wav) or paste a transcript
- Extract task, owner, deadline and supporting quote
- Generate a short meeting summary
- Edit tasks and their status (To do, In progress, Done)
- Download the board as CSV
 
**Authentication and authorization**
- None. The app is meant for a single user on their own computer. Do not expose it publicly.
 
**Data processing**
- Speech to text with Whisper
- Deadlines are read from a 15-day calendar given to the model
- The board is stored in `data/board.json`
 
**Error handling**
- A quote that is not found in the transcript triggers one retry
- Tasks are marked verified or not verified
- API and network errors are not yet handled in the app
 
**Real-time capabilities**
- None. Meetings are processed after they are recorded.
 
## 3. Tech Stack
 
| Area | Tool |
|---|---|
| Language | Python 3.11+ |
| Orchestration | LangGraph |
| LLM | gpt-oss-120b on Groq, through LangChain |
| Speech to text | Whisper large v3 turbo on Groq |
| Data validation | Pydantic |
| Interface | Streamlit |
| Storage | JSON file (no database) |
| Testing | pytest |
 
## 4. System Architecture
 
```mermaid
flowchart LR
    U[User] --> UI[Streamlit app]
    UI -->|audio| S[Speech service]
    S -->|transcript| E[Extractor agent]
    UI -->|pasted text| E
    E --> C[Quote checker]
    C -->|mismatch, retry once| E
    C --> M[Summarizer agent]
    M --> UI
    UI <--> B[(board.json)]
```
 
The components are Python modules that call each other directly. LangGraph passes a shared state between the workflow steps. Only the speech and LLM services call Groq over the internet.
 
## 5. Project Structure
 
```
meeting_tasks_project/
├── app.py              # entry point
├── core/               # settings and data models
├── services/           # LLM, speech, storage, CSV export
├── agents/             # extractor, checker, summarizer
├── workflow/           # LangGraph definition
├── ui/                 # sidebar and task board
├── tests/              # pytest tests
├── samples/            # sample transcript
├── requirements.txt
└── .env.example
```
 
## 6. Installation and Setup
 
```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # Windows: copy .env.example .env
python -m pytest
streamlit run app.py
```
 
## 7. Environment Variables
 
| Name | Required | Description |
|---|---|---|
| `GROQ_API_KEY` | Yes | Key from https://console.groq.com/keys |
 
```
GROQ_API_KEY=your_key_here
```
 
Never commit `.env`. It is listed in `.gitignore`.
 
## 8. API Documentation
 
This project exposes no HTTP endpoints of its own. It is a Streamlit app.
 
It calls Groq through two internal functions and one for summaries:
 
| Function | Input | Output |
|---|---|---|
| `transcribe(name, data)` | file name, audio bytes | transcript text |
| `ask_for_tasks(prompt)` | prompt text | list of tasks |
| `ask_for_text(prompt)` | prompt text | summary text |
 
Example task (illustrative):
 
```json
{
  "task": "Fix the login bug",
  "owner": "Arjun",
  "deadline": "2026-12-30",
  "quote": "Arjun, please fix the login bug by tomorrow."
}
```
 
## 9. Screenshots / Demo
 
_To be added._ Save images in a `docs/` folder and link them like this:
 
    ![Task board](docs/task-board.png)
 
Demo video: _link to be added_
 
## 10. Future Improvements
 
- Show clear messages for API and network errors
- Detect speakers in audio
- Check owners against an attendee list
- Replace the JSON file with SQLite
- Add login before hosting it online
- Add a FastAPI backend with documented endpoints
 
## 11. Author
 
**Bhaishnav D**
- GitHub: https://github.com/bhaishnavd
- LinkedIn: https://www.linkedin.com/in/bhaishnavd
