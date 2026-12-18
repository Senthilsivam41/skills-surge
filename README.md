# Skills Surge

A registry of agent skills. Each skill is a folder under `skills/` with a `SKILL.md` the agent can follow.

## Skills

| Skill | Folder | What it does |
| :--- | :--- | :--- |
| `agentic-ai-workflow` | [skills/agentic-ai-workflow](skills/agentic-ai-workflow) | Designs and tests LangChain and LangGraph agents with document retrieval, guardrails, evaluation, and gateway fallback. |
| `html-installable-app` | [skills/html-installable-app](skills/html-installable-app) | Turns an HTML page into an installable app for macOS and Windows, from Chrome, Edge, or another browser, on localhost or a website. Each open installs the latest files from the local repo folder. |
| `coding-agent-brief` | [skills/coding-agent-brief](skills/coding-agent-brief) | Turns a feature idea, bug note, PRD, or spec into a coding-agent prompt with exit-code checks, Given/When/Then criteria, and stop conditions. |
| `tweet-to-system-design-slide` | [skills/tweet-to-system-design-slide](skills/tweet-to-system-design-slide) | Converts concise technical or system-design tweets into a single 1280×720 HTML/SVG comparison slide. |

## html-installable-app

Point the agent at [skills/html-installable-app/SKILL.md](skills/html-installable-app/SKILL.md). The page must be served over `http://127.0.0.1` or `https://`. Opening the HTML file directly cannot install the app.

### Prerequisites

Install Git, Python 3, and Chrome or Edge. The updater uses the Python standard library, so there is no `pip` package to install. Confirm each tool after it is installed:

```bash
git --version
python3 --version
```

On Windows, `py -3 --version` is the Python check when `python3` is not on `PATH`.

**macOS** (Homebrew):

```bash
brew install git python@3
brew install --cask google-chrome
brew install --cask microsoft-edge
```

Install [Homebrew](https://brew.sh) first when `brew` is missing. Git is also available from `xcode-select --install`.

**Windows** (winget):

```powershell
winget install --id Git.Git -e --source winget
winget install --id Python.Python.3.13 -e --source winget
winget install --id Google.Chrome -e --source winget
winget install --id Microsoft.Edge -e --source winget
```

Edge is already present on many Windows machines. Install Chrome or Edge, not both, when one of them is already installed.

To serve a remote commit with `--from-remote`, the machine's git profile must already be able to read that remote. When it cannot, install GitHub CLI and sign in:

```bash
brew install gh
gh auth login
```

```powershell
winget install --id GitHub.cli -e --source winget
gh auth login
```

The folder reader works without that sign-in.

On each open, the app reads the files in a local repo folder. Start the reader from this repository:

```bash
python3 skills/html-installable-app/scripts/git-app-update.py --repo <local-repo-folder> --port 8765
```

`GET http://127.0.0.1:8765/latest` returns those files and a hash of their bytes. When the hash changes, the installed app reloads onto the new files. If the reader is not running, the app keeps its last copy.

`--from-remote` fetches `origin HEAD` with the git profile already on the machine and serves that commit. The script does not store a token. If the fetch fails, run the command without `--from-remote` and it serves the folder.

## coding-agent-brief

The skill is its own folder, [skills/coding-agent-brief](skills/coding-agent-brief). Install steps for Cursor / Grok Build, Claude, and ChatGPT are in [skills/coding-agent-brief/INSTALL.md](skills/coding-agent-brief/INSTALL.md).

From this repository, copy the skill into the home folders those products read:

```bash
python3 skills/coding-agent-brief/scripts/install.py --all
```

Point the agent at [skills/coding-agent-brief/SKILL.md](skills/coding-agent-brief/SKILL.md) and paste a feature idea, bug note, PRD, or spec. It returns a copy-pasteable prompt. Done is a command exit code, a concrete Given/When/Then result, or a numeric threshold on a frozen dataset.

## tweet-to-system-design-slide

Point the agent at [skills/tweet-to-system-design-slide/SKILL.md](skills/tweet-to-system-design-slide/SKILL.md) and paste a technical or system-design tweet. It returns one 1280×720 HTML/SVG comparison slide: a short title, a failure-mode subtitle, two architecture columns, and a one-line takeaway.

## Layout

```text
skills/<skill-name>/
  SKILL.md
  scripts/          # optional helpers that skill names
```

Add a skill by creating that folder and a row in the table above.

## License

[Apache License 2.0](LICENSE)
