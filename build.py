"""Generate the static portfolio from content/ using Python 3.11+."""
import json
import os
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VENV = ROOT / ".venv"
python = VENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")

# Use the project's interpreter even when the shell has a different Python active.
if __name__ == "__main__" and python.is_file() and Path(sys.prefix).resolve() != VENV.resolve():
    os.execv(python, [str(python), *sys.argv])

try:
    import tomllib
    import mistune
    from jinja2 import Environment, FileSystemLoader, StrictUndefined
    from markupsafe import Markup
except ModuleNotFoundError as error:
    raise SystemExit(
        f"Missing {error.name}. Set up the build with Python 3.11 or later:\n"
        "  python3 -m venv .venv\n"
        "  .venv/bin/python -m pip install -r requirements.txt\n"
        "  python3 build.py"
    ) from None

CONTENT = ROOT / "content"
markdown = mistune.create_markdown(escape=True)


def load_json(name):
    path = CONTENT / f"{name}.json"
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise ValueError(f"{path}: {error}") from error


def load_project(path):
    if not re.fullmatch(r"[a-z0-9_-]+", path.stem):
        raise ValueError(f"{path}: use lowercase letters, numbers, underscores or hyphens")
    text = path.read_text(encoding="utf-8")
    try:
        prefix, metadata, body = text.split("+++\n", 2)
        if prefix or not body.strip():
            raise ValueError("expected +++ metadata +++ followed by Markdown")
        project = tomllib.loads(metadata)
        project["date"] = date.fromisoformat(str(project["date"])).isoformat()
        if not project["title"] or not isinstance(project["stack"], list):
            raise ValueError("expected a title and a stack array")
    except (KeyError, ValueError) as error:
        raise ValueError(f"{path}: {error}") from error
    project["slug"] = path.stem
    project["body"] = Markup(markdown(body.strip()).strip())
    return project


def build():
    profile = load_json("profile")
    experience = sorted(
        load_json("experience"),
        key=lambda job: (job["end"] is None, job["end"] or "", job["start"]),
        reverse=True,
    )
    projects = [load_project(path) for path in sorted((CONTENT / "projects").glob("*.md"))]
    projects.sort(key=lambda project: project["date"], reverse=True)
    papers = load_json("papers")
    interests = load_json("interests")
    repos = {p["slug"]: p["github"] for p in projects if p.get("github")}

    for file in [profile["photo"], profile["resume"], *(p["file"] for p in papers.values())]:
        if not (ROOT / file).is_file():
            raise ValueError(f"Missing portfolio asset: {file}")
    links = []
    for interest in interests:
        for link in interest.get("links", []):
            if bool(link.get("project")) == bool(link.get("paper")):
                raise ValueError(f"Choose exactly one project or paper for {interest['topic']}")
            links.append(link)
    for item in projects + links:
        if item.get("paper") and item["paper"] not in papers:
            raise ValueError(f"Unknown paper '{item['paper']}' in {item.get('slug') or item['label']}")
    for item in links:
        if item.get("project") and item["project"] not in repos:
            raise ValueError(f"Missing project or GitHub URL for '{item['project']}'")

    env = Environment(
        loader=FileSystemLoader(ROOT / "templates"),
        undefined=StrictUndefined,
        autoescape=True,
        trim_blocks=True,
        lstrip_blocks=True,
        keep_trailing_newline=True,
    )
    html = env.get_template("index.html").render(
        profile=profile,
        skills=load_json("skills"),
        experience=experience,
        current=next((job for job in experience if job["end"] is None), None),
        projects=projects,
        repos=repos,
        interests=interests,
        papers=papers,
    )
    (ROOT / "index.html").write_text(html, encoding="utf-8")
    print(f"Built index.html with {len(projects)} projects and {len(papers)} papers")


if __name__ == "__main__":
    build()
