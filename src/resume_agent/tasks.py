from crewai import Task


def feedback_task(agent) -> Task:
    return Task(
        description=("Give feedback on the resume so it stands out for recruiters. Review every "
                     "section (summary, experience, projects, skills, education) and suggest "
                     "missing sections. Give an overall score out of 10. Resume:\n{resume}"),
        expected_output="The overall score followed by feedback in bullet points.",
        agent=agent)


def rewrite_task(agent, feedback) -> Task:
    return Task(
        description=("Rewrite the resume using the feedback. Improve wording and structure, but "
                     "NEVER make up facts, numbers, employers or skills. Resume:\n{resume}"),
        expected_output="The improved resume in markdown.",
        context=[feedback], agent=agent)


def research_task(agent, rewrite) -> Task:
    return Task(
        description=("Using the improved resume, find the 5 most relevant recent job postings in/near "
                     "{location} (remote is fine). Use the search tool and only report jobs you "
                     "actually found."),
        expected_output=("A numbered markdown list of 5 jobs: title, company, location, link, "
                         "and a short description of each."),
        context=[rewrite], agent=agent)


def tailor_task(agent) -> Task:
    return Task(
        description=("Tailor the resume to this job. Reorder and reword to emphasize matching skills "
                     "and projects; use the job's keywords only where they truthfully apply. Do NOT "
                     "invent experience. If an important requirement is missing from the resume, list "
                     "it under a final 'Gaps to address' note instead of faking it.\n\n"
                     "RESUME:\n{improved_resume}\n\nJOB DESCRIPTION:\n{job_description}"),
        expected_output="The tailored resume in markdown, followed by a short 'Gaps to address' list.",
        agent=agent)


def cover_letter_task(agent, tailor) -> Task:
    return Task(
        description=("Write a cover letter (250-350 words) for this job based on the tailored resume. "
                     "Reference real projects/skills from the resume only. Avoid generic filler.\n\n"
                     "JOB DESCRIPTION:\n{job_description}"),
        expected_output="A complete cover letter in markdown, ready to send.",
        context=[tailor], agent=agent)


def interview_task(agent, tailor) -> Task:
    return Task(
        description=("Create an interview prep guide for this job and candidate. Include: (1) a brief "
                     "company/role overview (search the web for the company), (2) 8 likely technical "
                     "questions with answer hints, (3) 5 behavioral questions with talking points drawn "
                     "from the resume, (4) 5 smart questions to ask the interviewer, (5) a short study "
                     "plan for the skill gaps.\n\nJOB DESCRIPTION:\n{job_description}"),
        expected_output="A structured markdown interview prep guide.",
        context=[tailor], agent=agent)
