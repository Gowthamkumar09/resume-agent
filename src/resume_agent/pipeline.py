from pathlib import Path

from crewai import Crew
from crewai_tools import SerperDevTool

from . import agents, tasks
from .config import OUT_DIR, get_llm, require_keys
from .exporters import md_to_docx, save_md
from .loader import extract_text_from_resume

IMPROVED_RESUME = OUT_DIR / "2_improved_resume.md"


def run_search(resume_path: str, location: str) -> None:
    """Stage 1: feedback -> improved resume -> 5 matching jobs."""
    require_keys()
    llm, search = get_llm(), SerperDevTool()
    resume = extract_text_from_resume(resume_path)

    t1 = tasks.feedback_task(agents.resume_advisor(llm))
    t2 = tasks.rewrite_task(agents.resume_writer(llm), t1)
    t3 = tasks.research_task(agents.job_researcher(llm, [search]), t2)

    Crew(agents=[t1.agent, t2.agent, t3.agent], tasks=[t1, t2, t3], verbose=True).kickoff(
        inputs={"resume": resume, "location": location})

    save_md(t1, OUT_DIR / "1_feedback.md")
    save_md(t2, IMPROVED_RESUME)
    save_md(t3, OUT_DIR / "3_jobs.md")
    print(f"\nDone. Open {OUT_DIR / '3_jobs.md'}, copy a job description into a .txt file, "
          f"then run the 'apply' command.")


def run_apply(resume_path: str, job_file: str) -> None:
    """Stage 2: tailored resume -> cover letter -> interview prep."""
    require_keys()
    llm, search = get_llm(), SerperDevTool()
    job_description = Path(job_file).read_text(encoding="utf-8")

    # Prefer the improved resume from stage 1; fall back to the original.
    if IMPROVED_RESUME.exists():
        resume = IMPROVED_RESUME.read_text(encoding="utf-8")
    else:
        resume = extract_text_from_resume(resume_path)

    t1 = tasks.tailor_task(agents.resume_tailor(llm))
    t2 = tasks.cover_letter_task(agents.cover_letter_writer(llm), t1)
    t3 = tasks.interview_task(agents.interview_coach(llm, [search]), t1)

    Crew(agents=[t1.agent, t2.agent, t3.agent], tasks=[t1, t2, t3], verbose=True).kickoff(
        inputs={"improved_resume": resume, "job_description": job_description})

    tailored = save_md(t1, OUT_DIR / "4_tailored_resume.md")
    cover = save_md(t2, OUT_DIR / "5_cover_letter.md")
    save_md(t3, OUT_DIR / "6_interview_prep.md")
    md_to_docx(tailored, OUT_DIR / "tailored_resume.docx")
    md_to_docx(cover, OUT_DIR / "cover_letter.docx")
    print(f"\nDone. Files saved in {OUT_DIR.resolve()}")
