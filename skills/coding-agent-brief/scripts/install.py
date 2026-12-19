#!/usr/bin/env python3
"""Copy coding-agent-brief into the skill folders Grok Build, Claude, and ChatGPT read."""

import argparse
import json
import shutil
import sys
import zipfile
from pathlib import Path

SKILL_NAME = "coding-agent-brief"
SOURCE_DIR = Path(__file__).resolve().parent.parent
SOURCE_SKILL = SOURCE_DIR / "SKILL.md"
PLUGIN_REL_HOME = "./.codex/plugins/coding-agent-brief"
PLUGIN_REL_PROJECT = "./plugins/coding-agent-brief"


def skill_name(path: Path) -> str:
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("name:"):
            return line.split(":", 1)[1].strip()
    raise SystemExit(f"{path} has no name field")


def require_source() -> None:
    if not SOURCE_SKILL.is_file():
        raise SystemExit(f"Missing {SOURCE_SKILL}")
    found = skill_name(SOURCE_SKILL)
    if found != SKILL_NAME:
        raise SystemExit(f"{SOURCE_SKILL} name is {found}, expected {SKILL_NAME}")
    if SOURCE_DIR.name != SKILL_NAME:
        raise SystemExit(f"Skill folder is {SOURCE_DIR.name}, expected {SKILL_NAME}")


def copy_tree(source: Path, destination: Path) -> None:
    if destination.exists():
        shutil.rmtree(destination)
    shutil.copytree(
        source,
        destination,
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
    )


def install_skill_folder(skills_root: Path) -> Path:
    skills_root.mkdir(parents=True, exist_ok=True)
    destination = skills_root / SKILL_NAME
    copy_tree(SOURCE_DIR, destination)
    installed = destination / "SKILL.md"
    if skill_name(installed) != SKILL_NAME:
        raise SystemExit(f"Installed name mismatch at {installed}")
    return installed


def write_plugin(plugin_root: Path) -> None:
    if plugin_root.exists():
        shutil.rmtree(plugin_root)
    skill_dir = plugin_root / "skills" / SKILL_NAME
    skill_dir.mkdir(parents=True)
    shutil.copy2(SOURCE_SKILL, skill_dir / "SKILL.md")
    manifest = {
        "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
        "name": SKILL_NAME,
        "version": "1.0.0",
        "description": (
            "Turns a feature idea, bug note, PRD, or spec into a verifiable "
            "coding-agent prompt."
        ),
        "license": "Apache-2.0",
    }
    (plugin_root / "plugin.json").write_text(
        json.dumps(manifest, indent=2) + "\n",
        encoding="utf-8",
    )


def merge_marketplace(path: Path, plugin_path: str) -> None:
    if path.exists():
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as error:
            raise SystemExit(f"{path} is not valid JSON: {error}") from error
        if not isinstance(data, dict):
            raise SystemExit(f"{path} must be a JSON object")
    else:
        data = {
            "name": "local-skills",
            "interface": {"displayName": "Local skills"},
            "plugins": [],
        }
    plugins = data.setdefault("plugins", [])
    if not isinstance(plugins, list):
        raise SystemExit(f"{path} plugins field must be a list")
    entry = {
        "name": SKILL_NAME,
        "source": {"source": "local", "path": plugin_path},
        "policy": {
            "installation": "AVAILABLE",
            "authentication": "ON_INSTALL",
        },
        "category": "Productivity",
    }
    for index, plugin in enumerate(plugins):
        if isinstance(plugin, dict) and plugin.get("name") == SKILL_NAME:
            plugins[index] = entry
            break
    else:
        plugins.append(entry)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def write_zip(destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.write(SOURCE_SKILL, f"{SKILL_NAME}/SKILL.md")


def skill_roots(root: Path, project: bool) -> dict[str, list[Path]]:
    if project:
        return {
            "grok": [
                root / ".agents" / "skills",
                root / ".cursor" / "skills",
                root / ".grok" / "skills",
            ],
            "claude": [root / ".claude" / "skills"],
            "chatgpt": [root / ".agents" / "skills"],
        }
    return {
        "grok": [
            root / ".agents" / "skills",
            root / ".cursor" / "skills",
        ],
        "claude": [root / ".claude" / "skills"],
        "chatgpt": [root / ".agents" / "skills"],
    }


def selected_products(args: argparse.Namespace) -> list[str]:
    if args.all:
        return ["grok", "claude", "chatgpt"]
    chosen = []
    if args.grok:
        chosen.append("grok")
    if args.claude:
        chosen.append("claude")
    if args.chatgpt:
        chosen.append("chatgpt")
    return chosen


def install(args: argparse.Namespace) -> int:
    require_source()
    products = selected_products(args)
    if not products and args.zip_path is None:
        raise SystemExit("Choose --all, one or more products, or --zip")
    root = args.project if args.project is not None else args.home
    roots = skill_roots(root, args.project is not None)
    planned: list[Path] = []
    for product in products:
        planned.extend(roots[product])
    if "chatgpt" in products:
        if args.project is not None:
            planned.append(root / "plugins" / SKILL_NAME)
            planned.append(root / ".agents" / "plugins" / "marketplace.json")
        else:
            planned.append(root / ".codex" / "plugins" / SKILL_NAME)
            planned.append(root / ".agents" / "plugins" / "marketplace.json")
    if args.zip_path is not None:
        planned.append(args.zip_path)

    if args.dry_run:
        for path in planned:
            print(path)
        return 0

    written: list[Path] = []
    installed_roots: list[Path] = []
    for product in products:
        for skills_root in roots[product]:
            if skills_root in installed_roots:
                continue
            installed_roots.append(skills_root)
            written.append(install_skill_folder(skills_root))
    if "chatgpt" in products:
        if args.project is not None:
            plugin_root = root / "plugins" / SKILL_NAME
            marketplace = root / ".agents" / "plugins" / "marketplace.json"
            plugin_path = PLUGIN_REL_PROJECT
        else:
            plugin_root = root / ".codex" / "plugins" / SKILL_NAME
            marketplace = root / ".agents" / "plugins" / "marketplace.json"
            plugin_path = PLUGIN_REL_HOME
        write_plugin(plugin_root)
        merge_marketplace(marketplace, plugin_path)
        written.append(plugin_root / "plugin.json")
        written.append(marketplace)
    if args.zip_path is not None:
        write_zip(args.zip_path)
        written.append(args.zip_path)
    for path in written:
        print(path)
    return 0


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Install coding-agent-brief for Grok Build, Claude, and ChatGPT."
    )
    parser.add_argument("--all", action="store_true", help="Install for all three products")
    parser.add_argument("--grok", action="store_true", help="Install for Cursor / Grok Build")
    parser.add_argument("--claude", action="store_true", help="Install for Claude Code")
    parser.add_argument(
        "--chatgpt",
        action="store_true",
        help="Install for Codex, the ChatGPT desktop app, and a local ChatGPT plugin",
    )
    parser.add_argument(
        "--home",
        type=Path,
        default=Path.home(),
        help="Home directory that receives user-level skill folders. Defaults to your home.",
    )
    parser.add_argument(
        "--project",
        type=Path,
        help="Project directory that receives project-level skill folders.",
    )
    parser.add_argument("--zip", dest="zip_path", type=Path, help="Write a Claude upload zip here")
    parser.add_argument("--dry-run", action="store_true", help="Print destination paths and write nothing")
    return parser.parse_args()


def main() -> int:
    return install(parse_args())


if __name__ == "__main__":
    sys.exit(main())
