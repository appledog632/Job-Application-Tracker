"""
tools.py
--------
Defines the tools our agents can use.

For this project we only need one tool: web search, so the
Researcher agent can look up real, current info about the company.

CrewAI ships a ready-made SerperDevTool that wraps the Serper.dev
search API (free tier: 2,500 searches). You just need an API key
from https://serper.dev in your .env file.
"""

from crewai_tools import SerperDevTool

# This tool can be handed to any agent that needs to search the web.
search_tool = SerperDevTool()