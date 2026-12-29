# Tommy Oh’s portfolio

Edit the files in [content/](content/). GitHub Pages rebuilds the site on every push to `main`. The root `index.html` is a generated preview. Changes made directly to it will be overwritten.

## Where to edit

| File | What it controls |
| --- | --- |
| [profile.json](content/profile.json) | Name, headline, school, location, terminal username, photo, résumé, social links and page metadata |
| [skills.json](content/skills.json) | Each heading and its list of tools or languages |
| [experience.json](content/experience.json) | Roles, dates and expandable accomplishments |
| [projects/](content/projects/) | One Markdown file for each project |
| [interests.json](content/interests.json) | Topics, descriptions and related links |
| [papers.json](content/papers.json) | Archive titles, years and PDF paths |

Use double quotes in JSON and omit the comma after the last item. Use paths relative to the repository root for local assets.

## Add a role

Copy an object in `experience.json`. Set `start` and `end` to months such as `"2026-05"`, or use `null` for an ongoing role’s end. Ongoing roles appear first, newest start first. Past roles follow by most recent end date, with later starts first for ties. The most recently started ongoing role also appears in the profile. Adding strings to `responsibilities` creates expandable tree lines. An empty array hides the toggle.

## Add a project

Copy [an existing project](content/projects/multiagent_development_framework.md) into `content/projects/`. The filename becomes the directory name on the page. Use lowercase letters, numbers, underscores or hyphens. A file called `my_tool.md` could contain the following.

```md
+++
title = "My Tool"
date = "2026-05-01"
stack = ["Python", "Docker"]
github = "https://github.com/your-account/my-tool"
+++

Describe the problem and what you built.

Use another paragraph for implementation details or results.
```

The block between `+++` lines uses TOML. The `github`, `youtube` and `paper` fields are optional. Add a YouTube URL as `youtube` to show a Watch demo button beside GitHub. To attach a report, add a line such as `paper = "mapf"` inside that block. Use a key from `papers.json`. Projects appear newest first.

## Add writing or update interests

Put a PDF in `assets/papers/` and add a unique key in `papers.json` with its title, year and file path. The archive count updates automatically.

Each interest needs a `topic` and `description`. Its optional `links` array can hold multiple buttons. Give each button a `label` and either a `paper` key or a `project` filename without `.md`. Projects need a GitHub URL. Paper buttons automatically include the year from `papers.json`.

## Local preview

Use Python 3.11 or later. Install dependencies once in a virtual environment.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

Run the build from the repository root after each edit and refresh the browser. The script automatically uses the project's `.venv` when present, so activation is optional.

```sh
python3 build.py
```

To start a local server, run `.venv/bin/python -m http.server 8785 --bind 127.0.0.1` in another terminal and open [the preview](http://127.0.0.1:8785/).

## Layout and deployment

[templates/index.html](templates/index.html) contains the Jinja layout. Styles and interactive behavior live in [style.css](assets/css/style.css) and [script.js](assets/js/script.js). [build.py](build.py) renders the page, checks referenced assets and resolves cross-links. Commit the generated preview alongside your content if you rebuild locally.

The [GitHub Actions workflow](.github/workflows/deploy.yml) publishes only the generated page and assets. You can also edit content directly on GitHub and let the workflow build it. The checked-in preview will then reflect those edits after the next local build.
