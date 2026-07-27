"""
tasks.py
--------
Defines the actual tasks each agent will perform, in order.

Notice how task outputs chain together via the `context` parameter -
that's what makes this a pipeline: the resume task can see the
research task's output, and the cover letter task can see both.
"""

from crewai import Task
from agents import researcher, resume_tailor, cover_letter_writer

# ---------------------------------------------------------------
# Task 1: Research the company
# ---------------------------------------------------------------
research_task = Task(
    description=(
        "Research the company {company_name}. Find out:\n"
        "1. What the company does and its mission\n"
        "2. Any recent news, product launches, or public statements\n"
        "3. What kind of culture/values they seem to emphasize\n\n"
        "Job description for context:\n{job_description}"
    ),
    expected_output=(
        "A concise research brief (5-8 bullet points) covering the "
        "company's mission, recent news, and culture signals - written "
        "so it can be used by other writers who haven't seen the raw "
        "search results."
    ),
    agent=researcher,
)

# ---------------------------------------------------------------
# Task 2: Tailor the resume
# ---------------------------------------------------------------
tailor_resume_task = Task(
    description=(
        "Using the candidate's resume below and the job description, "
        "rewrite and reorder the resume bullet points so they closely "
        "match the language and priorities of the job description. "
        "Do not invent any experience that isn't in the original resume.\n\n"
        "Candidate resume:\n{resume_text}\n\n"
        "Job description:\n{job_description}"
    ),
    expected_output=(
        "A tailored version of the resume's experience section, with "
        "bullet points reworded/reordered to match the job description's "
        "keywords and priorities, formatted in clean markdown."
    ),
    agent=resume_tailor,
)

# ---------------------------------------------------------------
# Task 3: Write the cover letter
# ---------------------------------------------------------------
write_cover_letter_task = Task(
    description=(
        "Write a personalized, concise (under 350 words) cover letter for "
        "{candidate_name} applying to {job_title} at {company_name}. "
        "Use the company research and the tailored resume points to make "
        "specific, genuine connections - avoid generic phrases and cliches."
    ),
    expected_output=(
        "A complete, ready-to-send cover letter in markdown, addressed "
        "professionally, under 350 words, with a clear opening, 2 body "
        "paragraphs connecting experience to the company, and a closing."
    ),
    agent=cover_letter_writer,
    context=[research_task, tailor_resume_task],
)