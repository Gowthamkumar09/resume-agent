> ⚠️ **Old version — no longer maintained.** The current version is **[ApplyPilot](https://github.com/Gowthamkumar09/ApplyPilot)**. This repo is kept for history only.

# Resume Agent

A multi-agent system built with [CrewAI](https://www.crewai.com/) that improves your resume, finds matching jobs, and then prepares a full application kit for the job you choose.

## What it does

```mermaid
flowchart LR
    R[Resume PDF/DOCX] --> A1[Resume Advisor]
    A1 --> A2[Resume Writer]
    A2 --> A3[Job Researcher]
    A3 --> J[5 matching jobs]
    J -->|you pick one| B1[Resume Tailor]
    B1 --> B2[Cover Letter Writer]
    B1 --> B3[Interview Coach]
```

**Stage 1: `search`**
1. **Resume Advisor** scores your resume and gives feedback
2. **Resume Writer** rewrites it (without inventing facts)
3. **Job Researcher** finds 5 recent matching jobs via web search

**Stage 2: `apply`** (after you pick a job)
4. **Resume Tailor** customizes the resume for that job and lists skill gaps
5. **Cover Letter Writer** writes a tailored cover letter
6. **Interview Coach** builds a prep guide (questions, talking points, study plan)

## Setup

```bash
git clone https://github.com/<your-username>/resume-agent.git
cd resume-agent
python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                              # then add your keys
```

You need:
- a **Gemini API key**: https://aistudio.google.com/apikey
- a **Serper API key** (job search): https://serper.dev (free tier)

To use OpenAI instead, set `MODEL_NAME=gpt-4o-mini` and `OPENAI_API_KEY` in `.env`.

## Usage

```bash
# Stage 1: feedback, improved resume, job list
python main.py search --resume sample/sample_resume.docx --location "Hyderabad"

# Open outputs/3_jobs.md, pick a job, paste its full description into a text file
# (see sample/sample_job.txt), then:
python main.py apply --resume sample/sample_resume.docx --job sample/sample_job.txt
```

Everything is saved to `outputs/`:

| File | Contents |
|---|---|
| `1_feedback.md` | Score and feedback |
| `2_improved_resume.md` | Rewritten resume |
| `3_jobs.md` | 5 matching jobs |
| `4_tailored_resume.md` / `.docx` | Resume tailored to your chosen job |
| `5_cover_letter.md` / `.docx` | Cover letter |
| `6_interview_prep.md` | Interview prep guide |

Prefer notebooks? The same pipeline is in `notebooks/Resume_Agent_V2_Complete.ipynb`.

## Project structure

```
resume-agent/
├── main.py                  # CLI entry point
├── src/resume_agent/
│   ├── config.py            # env keys, model selection
│   ├── loader.py            # PDF/DOCX text extraction
│   ├── agents.py            # the 6 agents
│   ├── tasks.py             # the 6 tasks
│   ├── pipeline.py          # stage 1 / stage 2 crews
│   └── exporters.py         # markdown cleanup, DOCX export
├── notebooks/               # notebook version
├── sample/                  # fake resume and job description for testing
└── outputs/                 # generated files (git-ignored)
```

## Notes

- Always review AI-generated resumes and cover letters before sending. The agents are told not to invent facts, but check anyway.
- Job results come from live web search and may include outdated or irrelevant postings.
- Your resume and outputs are ignored by git, so personal data stays off GitHub.

## Credits

Based on the structure of a CrewAI resume-agent tutorial notebook (3-agent feedback / rewrite / job-search flow). Add the original author and link here. The tailoring, cover letter and interview agents, the Gemini support, and the modular CLI were added on top.

## License

MIT, see [LICENSE](LICENSE).
