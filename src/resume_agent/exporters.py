import re
from pathlib import Path

import docx


def clean_md(text: str) -> str:
    """Strip an outer ```markdown fence from model output."""
    text = text.strip()
    text = re.sub(r"^```(?:markdown)?\s*", "", text)
    return re.sub(r"\s*```$", "", text).strip()


def save_md(task, path: Path) -> str:
    text = clean_md(task.output.raw)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return text


def md_to_docx(md_text: str, path: Path) -> None:
    d = docx.Document()
    for line in md_text.splitlines():
        s = line.strip()
        if not s:
            continue
        if s.startswith("#"):
            level = min(len(s) - len(s.lstrip("#")), 3)
            d.add_heading(s.lstrip("#").strip().replace("**", ""), level=level)
        elif s.startswith(("- ", "* ")):
            d.add_paragraph(s[2:].replace("**", ""), style="List Bullet")
        else:
            d.add_paragraph(s.replace("**", ""))
    d.save(path)
