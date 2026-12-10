from crewai import Agent


# ---- Stage 1: feedback -> rewrite -> job search ----------------------------
def resume_advisor(llm) -> Agent:
    return Agent(
        role="Professional Resume Advisor",
        goal="Give feedback on the resume to make it stand out in the job market.",
        backstory="With a strategic mind and an eye for detail, you excel at giving "
                  "feedback that highlights the most relevant skills and experiences.",
        llm=llm, verbose=True)


def resume_writer(llm) -> Agent:
    return Agent(
        role="Professional Resume Writer",
        goal="Rewrite the resume using the advisor's feedback, without inventing facts.",
        backstory="You refine resumes to highlight the most relevant skills and "
                  "achievements, in clean ATS-friendly formatting.",
        llm=llm, verbose=True)


def job_researcher(llm, tools) -> Agent:
    return Agent(
        role="Senior Recruitment Consultant",
        goal="Find the 5 most relevant, recently posted jobs for the improved resume and location.",
        backstory="You scan resumes quickly, identify suitable roles, and find recent "
                  "openings at the preferred location.",
        tools=tools, llm=llm, verbose=True)


# ---- Stage 2: tailor -> cover letter -> interview prep ---------------------
def resume_tailor(llm) -> Agent:
    return Agent(
        role="Resume Tailoring Specialist",
        goal="Customize the improved resume for one specific job, using only true information.",
        backstory="You mirror a job description's keywords and priorities so a resume "
                  "passes ATS screens and speaks to the hiring manager.",
        llm=llm, verbose=True)


def cover_letter_writer(llm) -> Agent:
    return Agent(
        role="Cover Letter Writer",
        goal="Write a concise, genuine cover letter tailored to the job.",
        backstory="You write specific, confident cover letters that connect a candidate's "
                  "real experience to the employer's needs, with no cliches.",
        llm=llm, verbose=True)


def interview_coach(llm, tools) -> Agent:
    return Agent(
        role="Interview Coach",
        goal="Prepare the candidate for interviews for this exact role.",
        backstory="You are a hiring manager turned coach who knows what interviewers ask "
                  "and how strong candidates answer.",
        tools=tools, llm=llm, verbose=True)
