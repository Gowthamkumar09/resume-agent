"""Resume Agent CLI.

Stage 1:  python main.py search --resume resume.pdf --location "Hyderabad"
Stage 2:  python main.py apply  --resume resume.pdf --job job.txt
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from resume_agent.pipeline import run_apply, run_search  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser(description="Multi-agent resume improvement and job application kit")
    sub = parser.add_subparsers(dest="command", required=True)

    s = sub.add_parser("search", help="Stage 1: feedback, improved resume, job search")
    s.add_argument("--resume", required=True, help="Path to resume (.pdf or .docx)")
    s.add_argument("--location", required=True, help="Preferred job location, e.g. Bengaluru")

    a = sub.add_parser("apply", help="Stage 2: tailored resume, cover letter, interview prep")
    a.add_argument("--resume", required=True, help="Path to resume (used if stage 1 wasn't run)")
    a.add_argument("--job", required=True, help="Text file containing the full job description")

    args = parser.parse_args()
    if args.command == "search":
        run_search(args.resume, args.location)
    else:
        run_apply(args.resume, args.job)


if __name__ == "__main__":
    main()
