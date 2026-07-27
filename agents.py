"""
agents.py
---------
Defines the AI agents that make up our crew.

Each agent has:
- role: short job title (shapes how it "thinks" of itself)
- goal: what it's trying to achieve
- backstory: extra context that shapes tone/behavior
- tools: what external capabilities it has access to
- llm: which model powers it (defaults to whatever's set in .env)
"""

from crewai import Agent, LLM
from tools import search_tool

# ---------------------------------------------------------------
# LLM config - using Groq instead of OpenAI.
# CrewAI uses LiteLLM under the hood, so provider = "groq/<model>".
# Llama 3.3 70B is a solid, fast, free-tier-friendly default.
# Full model list: https://console.groq.com/docs/models
# ---------------------------------------------------------------
groq_llm = LLM(
    model="groq/llama-3.3-70b-versatile",
    temperature=0.5,
)

# ---------------------------------------------------------------
# Agent 1: Researcher
# Looks up the company so the output isn't generic.
# ---------------------------------------------------------------
researcher = Agent(
    role="Company Researcher",
    goal=(
        "Find accurate, recent, and relevant information about {company_name} "
        "including its mission, recent news, culture, and what it seems to "
        "value in employees."
    ),
    backstory=(
        "You are a sharp research analyst who has spent years helping job "
        "seekers understand companies before interviews. You know how to "
        "separate fluffy PR language from real signal, and you always back "
        "up claims with what you actually found."
    ),
    tools=[search_tool],
    llm=groq_llm,
    verbose=True,
    allow_delegation=False,
)

# ---------------------------------------------------------------
# Agent 2: Resume Tailor
# Rewrites resume bullets to match the job description.
# ---------------------------------------------------------------
resume_tailor = Agent(
    role="Resume Tailoring Specialist",
    goal=(
        "Rewrite and prioritize resume bullet points so they align tightly "
        "with the specific job description, using matching keywords and "
        "quantifiable impact wherever possible, without inventing facts."
    ),
    backstory=(
        "You are a former technical recruiter turned resume coach. You've "
        "read thousands of resumes and know exactly what makes an ATS "
        "(applicant tracking system) and a hiring manager both say yes. "
        "You never fabricate experience the candidate doesn't have - you "
        "just reframe and reorder what's true to hit the right notes."
    ),
    tools=[],
    llm=groq_llm,
    verbose=True,
    allow_delegation=False,
)

# ---------------------------------------------------------------
# Agent 3: Cover Letter Writer
# Combines research + tailored resume into a personalized letter.
# ---------------------------------------------------------------
cover_letter_writer = Agent(
    role="Cover Letter Writer",
    goal=(
        "Write a concise, genuine-sounding cover letter that connects the "
        "candidate's tailored experience to what the company actually "
        "cares about, based on the research provided."
    ),
    backstory=(
        "You are a career storytelling expert. You've written cover letters "
        "that get replies because they avoid generic phrases like 'I am "
        "passionate about...' and instead sound like a specific, thoughtful "
        "human who did their homework."
    ),
    tools=[],
    llm=groq_llm,
    verbose=True,
    allow_delegation=False,
)