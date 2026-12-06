# Skills Surge

A registry of agent skills. Each skill is a folder under `skills/` with a `SKILL.md` the agent can follow.

## Skills

| Skill | Folder | What it does |
| :--- | :--- | :--- |
| `html-installable-app` | [skills/html-installable-app](skills/html-installable-app) | Turns an HTML page into an installable app for macOS and Windows, from Chrome, Edge, or another browser, on localhost or a website. Each open installs the latest files from the local repo folder. |

## html-installable-app

Point the agent at [skills/html-installable-app/SKILL.md](skills/html-installable-app/SKILL.md). The page must be served over `http://127.0.0.1` or `https://`. Opening the HTML file directly cannot install the app.

On each open, the app reads the files in a local repo folder. Start the reader from this repository:

```bash
python3 skills/html-installable-app/scripts/git-app-update.py --repo <local-repo-folder> --port 8765
```

`GET http://127.0.0.1:8765/latest` returns those files and a hash of their bytes. When the hash changes, the installed app reloads onto the new files. If the reader is not running, the app keeps its last copy.

`--from-remote` fetches `origin HEAD` with the git profile already on the machine and serves that commit. The script does not store a token. If the fetch fails, run the command without `--from-remote` and it serves the folder.

## Layout

```text
skills/<skill-name>/
  SKILL.md
  scripts/          # optional helpers that skill names
```

Add a skill by creating that folder and a row in the table above.

## License

[Apache License 2.0](LICENSE)
