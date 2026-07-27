# 📝 Job Application Assistant

An AI crew that researches a company, tailors your resume, and writes a personalized cover letter — powered by [CrewAI](https://github.com/joaomdmoura/crewAI) and [Groq](https://groq.com).

Paste in a job posting and your resume, and three specialized AI agents work together like a small team to produce a cover letter that's actually grounded in real information about the company — not generic filler.

---

## How it works

Three agents run in sequence, each handing its output to the next:

```
┌─────────────────┐     ┌──────────────────────┐     ┌───────────────────────┐
│  🔎 Researcher   │ ──▶ │  ✍️ Resume Tailor     │ ──▶ │  💌 Cover Letter Writer │
│  Searches the    │     │  Rewrites your        │     │  Combines research +   │
│  web for company │     │  resume bullets to     │     │  tailored resume into  │
│  info & culture  │     │  match the job posting │     │  a genuine cover letter│
└─────────────────┘     └──────────────────────┘     └───────────────────────┘
```

- **Researcher** — uses live web search to find the company's mission, recent news, and culture signals
- **Resume Tailor** — reorders and rewrites your resume bullets to match the job description's language, without inventing experience
- **Cover Letter Writer** — writes a concise, specific letter using what the other two agents found

## Features

- 🌐 Live web research on the target company
- 📄 Upload your resume as PDF or DOCX (or just paste text)
- ⚡ Runs on Groq for fast inference
- 🖥️ Clean Streamlit interface, works locally or deployed
- ⬇️ Download the final cover letter as Markdown

## Tech stack

| Piece | Tool |
|---|---|
| Agent orchestration | [CrewAI](https://github.com/joaomdmoura/crewAI) |
| LLM inference | [Groq](https://groq.com) (Llama 3.3 70B) |
| Web search tool | [Serper.dev](https://serper.dev) |
| Frontend | [Streamlit](https://streamlit.io) |
| Resume parsing | `pypdf`, `python-docx` |

## Project structure

```
job_app_crew/
├── agents.py          # Agent definitions (roles, goals, backstories)
├── tasks.py           # What each agent is assigned to do
├── tools.py           # Web search tool the researcher uses
├── crew.py            # Wires agents + tasks together, runs the crew
├── resume_parser.py   # Extracts text from uploaded PDF/DOCX resumes
├── app.py             # Streamlit web interface
├── main.py            # Terminal/CLI version
└── requirements.txt
```

## Setup

**1. Clone the repo**
```bash
git clone https://github.com/yourusername/job-app-crew.git
cd job-app-crew
```

**2. Create a virtual environment (Python 3.10+)**
```bash
python3 -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Add your API keys**

Create a `.env` file in the project root:
```
GROQ_API_KEY=gsk_your_key_here
SERPER_API_KEY=your_key_here
```

- Get a free Groq key at [console.groq.com/keys](https://console.groq.com/keys)
- Get a free Serper key (2,500 searches) at [serper.dev](https://serper.dev)

## Usage

**Web interface (recommended)**
```bash
streamlit run app.py
```

**Terminal version**
```bash
python main.py
```

## Deployment

This app is deployed on [Streamlit Community Cloud](https://share.streamlit.io) for free. To deploy your own copy:

1. Push this repo to your own GitHub account
2. Go to [share.streamlit.io](https://share.streamlit.io) → New app → select your repo → set main file to `app.py`
3. In the app's **Settings → Secrets**, add:
   ```toml
   GROQ_API_KEY = "gsk_your_key"
   SERPER_API_KEY = "your_key"
   ```
4. Deploy

Your `.env` file stays local and is never pushed to GitHub (see `.gitignore`).

## Why I built this

This project was a hands-on way to learn agentic AI systems — specifically how to design agents with distinct roles, chain their outputs into a pipeline, and give an agent access to real-time tools (web search) instead of relying purely on a model's training data.
