---
name: html-installable-app
description: Converts an HTML page into an installable desktop app for macOS and Windows from Chrome, Microsoft Edge, or another browser, opened on localhost or from a website. On each open it installs the latest files from the local repo folder, and from the git remote when that profile can fetch. Use when the user asks to make an HTML page installable, a PWA, a desktop app, or to update an installed page from the local repo or from git on Mac or Windows.
---

# HTML page to installable app

Every time the app is accessed it pulls the latest change from the source. It pulls the latest code from the local repo folder. When the git profile can reach the remote, it can also pull the latest value from the git repo through the web, assuming those credentials are already available on the local machine as the git profile.

Read the installed `pwa-expert` skill for the generic manifest, service worker, and install-prompt mechanics. This skill wins where they differ.

## Validate first

Do this before editing the page. Stop when a check fails.

1. The page is opened over `http://127.0.0.1` or `https://`. `file://` cannot install a service worker.
2. The page lives in a git working tree. `git rev-parse --is-inside-work-tree` prints `true`.
3. The folder contains `index.html`. That folder is the update source. The app must install these on-disk files even when the remote cannot be read.
4. Optional remote check: `git ls-remote origin HEAD`. If it fails, keep the local folder path and tell the user. Sign-in is `gh auth login` or their own git credential setup. Do not look for tokens, credential files, SSH keys, or environment secrets. Do not put a token in the page, the service worker, the manifest, or the remote URL.
5. Confirm the browser cannot use that git profile. An unauthenticated GET of the GitHub API or raw page does not receive the git login. A private repo returns 404. Do not use those URLs as the update source.

## What to add

Desktop install, macOS and Windows, Chrome and Edge:

- `manifest.json` (not `.webmanifest` as the only copy). `name`, `short_name`, `start_url: "/"`, `scope: "/"`, `display: "standalone"`, `display_override` starting with `standalone`, `launch_handler.client_mode: "navigate-existing"`, `prefer_related_applications: false`. Do not set `orientation` to portrait.
- PNG icons: 192 and 512 with `purpose: "any"`, one 512 `maskable`, plus 48, 144, 150, and 256 for the Windows taskbar and Start tile. Derive them from the page's existing icon. Pad a maskable icon with the icon's own corner color.
- `browserconfig.xml` pointing at the 48, 150, and 256 icons, with the page's tile color.
- In the page head: manifest link, `theme-color`, `mobile-web-app-capable`, the Apple web-app metas, `apple-touch-icon`, and `msapplication-TileColor`, `msapplication-TileImage`, `msapplication-config`.
- A service worker at `sw.js` with a fetch handler. Register it with a relative URL so the scope is `/`.
- An install control that calls `beforeinstallprompt` when the browser fires it. Edge on Windows also installs from the address-bar app icon or **Settings and more → Apps → Install this site as an app**.

If the project publishes a second copy (for example a Worker `assets.directory`), write the same page, manifest, service worker, tile config, and icons there.

Serve `manifest.json` as `application/manifest+json` and `sw.js` as `text/javascript` with `Cache-Control: no-cache`.

## Update on every open

The page's JavaScript cannot see the git profile or the repo folder. Run [scripts/git-app-update.py](scripts/git-app-update.py) on the HTML page's machine. It binds to `127.0.0.1` only and answers `GET /latest` with the app files currently in the repo folder (`index.html`, manifest, service worker, tile config, favicon, and `icons/*.png`). The version is a hash of those bytes, so a saved edit in the folder is a new version. It does not print credentials.

```bash
python3 skills/html-installable-app/scripts/git-app-update.py --repo <local-repo-folder> --print-sha
python3 skills/html-installable-app/scripts/git-app-update.py --repo <local-repo-folder> --port 8765
```

`--from-remote` fetches `origin HEAD` with the existing git profile and serves that commit instead of the folder. If the fetch fails, use the folder command above.

On load, on becoming visible, and hourly while open, the app fetches `http://127.0.0.1:8765/latest`.

- Same hash as the installed copy: leave the open app as it is.
- Different hash: write those files into the app cache, remember the hash, and reload once.
- Updater unreachable: keep the last installed copy. Do not ask the user to paste a token.

A website origin calling localhost needs the updater's CORS and private-network headers (the script sends them). The browser may ask once for permission to reach the local machine. Local opens of `http://127.0.0.1` are same-machine and do not need that prompt.

The service worker:

- Serves the installed snapshot for navigations, so an open app does not change underneath the user until the new files are installed.
- Does not intercept `/sw.js`.
- Does not cache the updater response.
- Deletes older cache names on activate.

## Install check

From `http://127.0.0.1` or the website:

- Manifest request is 200 and `display` is `standalone`. Icons include 192, 512, and the Windows sizes.
- Service worker reaches `activated`.
- With the updater running, `/latest` has `"source": "local-folder"` and its hash matches `--print-sha`. A second open with the same folder hash does not reload. After a file in that folder changes, the next open installs the new hash.
- `file://` is not the install URL.

Do not copy sample brands or sample page copy from pwa-expert into the user's page.
