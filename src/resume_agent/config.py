import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

OUT_DIR = Path(os.getenv("OUTPUT_DIR", "outputs"))
MODEL_NAME = os.getenv("MODEL_NAME", "gemini/gemini-2.0-flash")


def require_keys() -> None:
    """Fail early with a clear message if API keys are missing."""
    missing = []
    if MODEL_NAME.startswith("gemini") and not os.getenv("GEMINI_API_KEY"):
        missing.append("GEMINI_API_KEY")
    if not MODEL_NAME.startswith("gemini") and not os.getenv("OPENAI_API_KEY"):
        missing.append("OPENAI_API_KEY")
    if not os.getenv("SERPER_API_KEY"):
        missing.append("SERPER_API_KEY")
    if missing:
        raise SystemExit(
            f"Missing: {', '.join(missing)}. Copy .env.example to .env and add your keys."
        )


def get_llm():
    from crewai import LLM

    return LLM(model=MODEL_NAME, temperature=0.4)
