"""
crew.py
-------
Assembles the agents + tasks into a Crew and runs it.

Process.sequential means: research_task runs first, then
tailor_resume_task, then write_cover_letter_task - each one able
to see the outputs of the ones before it (via `context` in tasks.py).
"""

from dotenv import load_dotenv
load_dotenv()  # loads OPENAI_API_KEY / SERPER_API_KEY from your .env file

from crewai import Crew, Process
from agents import researcher, resume_tailor, cover_letter_writer
from tasks import research_task, tailor_resume_task, write_cover_letter_task

job_application_crew = Crew(
    agents=[researcher, resume_tailor, cover_letter_writer],
    tasks=[research_task, tailor_resume_task, write_cover_letter_task],
    process=Process.sequential,
    verbose=True,
)


def run(company_name: str, job_title: str, job_description: str,
        candidate_name: str, resume_text: str):
    """
    Kicks off the crew with the specific job application details.
    Returns the final result (the cover letter), with intermediate
    outputs printed to the console along the way.
    """
    inputs = {
        "company_name": company_name,
        "job_title": job_title,
        "job_description": job_description,
        "candidate_name": candidate_name,
        "resume_text": resume_text,
    }
    result = job_application_crew.kickoff(inputs=inputs)
    return result


if __name__ == "__main__":
    # Quick manual test - edit these values or run main.py instead
    # for a friendlier interactive version.
    output = run(
        company_name="Anthropic",
        job_title="Software Engineer",
        job_description="We are looking for a software engineer experienced "
                         "in Python, distributed systems, and AI tooling...",
        candidate_name="Jordan Lee",
        resume_text="Software engineer with 3 years experience building "
                     "backend APIs in Python and Node.js. Led migration of "
                     "a monolith to microservices, reducing latency by 30%.",
    )
    print("\n\n===== FINAL COVER LETTER =====\n")
    print(output)