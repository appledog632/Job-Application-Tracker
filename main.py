"""
main.py
-------
Interactive entry point. Run this with `python main.py` and it will
ask you for the details, then run the crew.
"""

from crew import run

if __name__ == "__main__":
    print("=== Job Application Assistant (CrewAI) ===\n")

    company_name = input("Company name: ").strip()
    job_title = input("Job title: ").strip()
    print("Paste the job description, then press Enter twice when done:")
    jd_lines = []
    while True:
        line = input()
        if line == "":
            break
        jd_lines.append(line)
    job_description = "\n".join(jd_lines)

    candidate_name = input("Your name: ").strip()
    print("Paste your resume text (experience section is enough), "
          "then press Enter twice when done:")
    resume_lines = []
    while True:
        line = input()
        if line == "":
            break
        resume_lines.append(line)
    resume_text = "\n".join(resume_lines)

    print("\nRunning the crew... this can take 30-90 seconds.\n")

    result = run(
        company_name=company_name,
        job_title=job_title,
        job_description=job_description,
        candidate_name=candidate_name,
        resume_text=resume_text,
    )

    print("\n\n===== FINAL COVER LETTER =====\n")
    print(result)

    with open("output_cover_letter.md", "w") as f:
        f.write(str(result))
    print("\nAlso saved to output_cover_letter.md")