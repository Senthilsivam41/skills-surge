# Install coding-agent-brief

The skill is the folder [skills/coding-agent-brief](.). `SKILL.md` is what the agent follows. This file is how to put that folder where Cursor / Grok Build, Claude, and ChatGPT look.

Run the commands from the root of this repository. On Windows, use `py -3` where the steps say `python3`.

## Install for all three

```bash
python3 skills/coding-agent-brief/scripts/install.py --all
```

That copies this folder to:

| Product | Folder |
| :--- | :--- |
| Cursor / Grok Build, Agents Window and Terminal UI | `~/.agents/skills/coding-agent-brief/` |
| Cursor / Grok Build Agents Window, and Cloud Agent skill sync | `~/.cursor/skills/coding-agent-brief/` |
| Claude Code | `~/.claude/skills/coding-agent-brief/` |
| Codex, and the ChatGPT desktop app | `~/.agents/skills/coding-agent-brief/` |

It also writes a local ChatGPT plugin at `~/.codex/plugins/coding-agent-brief/` and adds that plugin to `~/.agents/plugins/marketplace.json`. An existing marketplace keeps its other plugins. The script adds or replaces only the `coding-agent-brief` entry.

Confirm the copies:

```bash
python3 -c "from pathlib import Path; home=Path.home();
paths=[home/'.agents/skills/coding-agent-brief/SKILL.md', home/'.cursor/skills/coding-agent-brief/SKILL.md', home/'.claude/skills/coding-agent-brief/SKILL.md', home/'.codex/plugins/coding-agent-brief/plugin.json'];
missing=[str(p) for p in paths if not p.is_file()];
print('ok' if not missing else 'missing: ' + ', '.join(missing))"
```

`ok` means each file is in place. Open a new chat in each product before asking it to write a brief.

To see the paths without writing them:

```bash
python3 skills/coding-agent-brief/scripts/install.py --all --dry-run
```

To install into one project instead of your home directory:

```bash
python3 skills/coding-agent-brief/scripts/install.py --all --project /path/to/repo
```

That writes `.agents/skills/`, `.cursor/skills/`, and `.grok/skills/` for Grok Build, `.claude/skills/` for Claude Code, and `.agents/skills/` plus `plugins/coding-agent-brief/` for ChatGPT and Codex in that repo.

## Cursor / Grok Build

Grok Build reads `~/.agents/skills/` from both the Agents Window and the Terminal UI. The Agents Window also reads `~/.cursor/skills/`. Cloud Agent sync reads `~/.cursor/skills/` only.

```bash
python3 skills/coding-agent-brief/scripts/install.py --grok
```

The same copy by hand:

```bash
mkdir -p ~/.agents/skills ~/.cursor/skills
cp -R skills/coding-agent-brief ~/.agents/skills/
cp -R skills/coding-agent-brief ~/.cursor/skills/
test -f ~/.agents/skills/coding-agent-brief/SKILL.md
test -f ~/.cursor/skills/coding-agent-brief/SKILL.md
```

```powershell
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.agents\skills", "$env:USERPROFILE\.cursor\skills" | Out-Null
Copy-Item -Recurse -Force skills\coding-agent-brief "$env:USERPROFILE\.agents\skills\coding-agent-brief"
Copy-Item -Recurse -Force skills\coding-agent-brief "$env:USERPROFILE\.cursor\skills\coding-agent-brief"
Test-Path "$env:USERPROFILE\.agents\skills\coding-agent-brief\SKILL.md"
Test-Path "$env:USERPROFILE\.cursor\skills\coding-agent-brief\SKILL.md"
```

Both `Test-Path` commands print `True`.

In the Agents Window, open Customize in the sidebar and go to Skills. `coding-agent-brief` is listed there. In a new Agent chat, type `/` and choose `coding-agent-brief`, or ask it to write a prompt for a coding agent.

For Cloud Agents: open Settings, then Agents, and under Context and Tools turn on Sync Skills for Cloud Agents. That syncs `~/.cursor/skills/`.

Paths and the sync control are documented at [Agent skills](https://docs.grok.com/build/agents-window/skills).

## Claude

Claude Code reads `~/.claude/skills/` for every project on this machine, and `.claude/skills/` inside a repository. claude.ai and the Claude desktop app take a zip upload.

### Claude Code

```bash
python3 skills/coding-agent-brief/scripts/install.py --claude
```

```bash
mkdir -p ~/.claude/skills
cp -R skills/coding-agent-brief ~/.claude/skills/
test -f ~/.claude/skills/coding-agent-brief/SKILL.md
```

```powershell
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.claude\skills" | Out-Null
Copy-Item -Recurse -Force skills\coding-agent-brief "$env:USERPROFILE\.claude\skills\coding-agent-brief"
Test-Path "$env:USERPROFILE\.claude\skills\coding-agent-brief\SKILL.md"
```

Start Claude Code with `claude`. Type `/skills`, or `/coding-agent-brief`. If the session was already open, type `/reload-skills`.

Skill locations are documented at [Extend Claude with skills](https://code.claude.com/docs/en/skills).

### claude.ai and the Claude desktop app

Build a zip whose top entry is the skill folder:

```bash
python3 skills/coding-agent-brief/scripts/install.py --zip coding-agent-brief.zip
unzip -l coding-agent-brief.zip
```

The listing includes `coding-agent-brief/SKILL.md`.

```powershell
py -3 skills\coding-agent-brief\scripts\install.py --zip coding-agent-brief.zip
```

In claude.ai, open your skills. In the desktop app, select Customize, then Skills. Select Add, then Upload skill, and choose `coding-agent-brief.zip`. Turn the skill on. In a new chat, ask Claude to write a coding-agent prompt, or invoke `/coding-agent-brief`.

On Team and Enterprise plans, an Owner has to allow user-created skills before Upload skill appears.

Upload steps are documented at [Create custom skills](https://claude.com/docs/skills/how-to).

## ChatGPT

Codex and the ChatGPT desktop app load a standalone skill from `~/.agents/skills/`. Chat on the web, and Chat on mobile, load a skill when it is inside a plugin.

### Codex and the ChatGPT desktop app

```bash
python3 skills/coding-agent-brief/scripts/install.py --chatgpt
```

```bash
mkdir -p ~/.agents/skills
cp -R skills/coding-agent-brief ~/.agents/skills/
test -f ~/.agents/skills/coding-agent-brief/SKILL.md
```

```powershell
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.agents\skills" | Out-Null
Copy-Item -Recurse -Force skills\coding-agent-brief "$env:USERPROFILE\.agents\skills\coding-agent-brief"
Test-Path "$env:USERPROFILE\.agents\skills\coding-agent-brief\SKILL.md"
```

Restart Codex if the skill does not appear. In Codex CLI or the IDE extension, run `/skills` or type `$coding-agent-brief`. In the ChatGPT desktop app, open Skills in the sidebar, or type `@` and choose `coding-agent-brief`.

Older Codex installs still read `~/.codex/skills/`. Current Codex reads `~/.agents/skills/`.

Skill folders are documented at [Build skills](https://learn.chatgpt.com/docs/build-skills.md).

### ChatGPT on the web

`--chatgpt` also writes:

- `~/.codex/plugins/coding-agent-brief/plugin.json`
- `~/.codex/plugins/coding-agent-brief/skills/coding-agent-brief/SKILL.md`
- an entry in `~/.agents/plugins/marketplace.json` whose path is `./.codex/plugins/coding-agent-brief`

Restart the ChatGPT desktop app. The plugin is listed from that local marketplace. Install it there. A workspace admin can then publish it to the workspace, which is how Chat on the web and mobile receive it.

Plugin layout and the personal marketplace are documented at [Package your plugin](https://developers.openai.com/plugins/build/plugins).

## Try it

In a new chat:

```text
Write a coding-agent brief for this bug: checkout totals ignore the tax-exempt flag. Tests are pytest tests/test_checkout.py.
```

The reply is a prompt with a task, guardrails, a failing-test checkpoint, commands that must exit 0, a Given/When/Then case, and stop conditions.
