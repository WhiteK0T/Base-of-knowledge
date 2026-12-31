# CLAUDE.md

These project rules apply to Claude Code and Codex. If available, read the local `memory/MEMORY.md` index and the entries relevant to the task. Keep personal configuration and machine-specific observations local.

Before diagnosing a system, establish which machine the user means and check where commands actually run, with what permissions. Treat saved environment details as dated observations. A result from one session, sandbox or host only describes that environment.

## What this repository is

This is an **Obsidian knowledge-base vault**, not a software project. It is a personal "second brain" of Markdown notes, written primarily in **Russian**. There is no build, lint, or test step — changes are made by editing/creating `.md` files. Obsidian reads the vault directly; the `.obsidian/` directory holds app config and plugins.

When asked to "add a note" or "document X", create or edit a Markdown file following the conventions below. Match the existing language of the surrounding notes (Russian for content; code/commands stay as-is).

For targeted additions, preserve the original wording and structure wherever possible. Before finishing a new note, check its facts, sources, formatting and links. Add links from relevant existing notes when they help readers navigate between topics.

**Talk to the owner in Russian** — summaries, questions and reports in chat; code, commands, paths and file names stay as they are.

**Notes are viewed in two places — Obsidian and GitHub** (the repository is public). Every note must render correctly in both: plain relative Markdown links, no hand-made TOC, collapsible blocks via `<details>` (see the conventions below).

## Layout

Top-level folders group notes by domain, e.g. `AI/`, `VCS/`, `Network/`, `Linux/`, `Programming/`, `Security/`, `Pentest/`, `Health/`, `Education/`, `Windows/`, `Drones/`, `Apps/`, `Tools/`. Each domain is further nested by topic (`Linux/Package-Manager/`, `Programming/Java/JCF/`, `VCS/GitHub/`, etc.).

**`Pentest/` vs `Security/`:** **offensive** tooling lives in `Pentest/`, split by area — `Pentest/Web/`, `Pentest/Windows-AD/`, `Pentest/Wireless/`, `Pentest/Recon/` (OSINT), `Pentest/Social-Engineering/`, `Pentest/Frameworks/`. `Security/` keeps CVE writeups (`Security/Vulns/`), forensics, radio/SDR, privacy and **defensive** tools. New offensive-tool notes go under `Pentest/<area>`; CVE research and defensive/privacy notes stay in `Security/`.

**Where other topics go:**

| Topic | Folder | Notes |
| :--- | :--- | :--- |
| Containers (Docker, runc, containerd, LXC, podman, namespaces/cgroups/OverlayFS) | `Linux/Containers/` | images in `Cache/Containers/`; container CVEs still go to `Security/Vulns/` |
| Kali Linux (установка, live/persistence, выпуски, NetHunter, настройка) | `Linux/Kali/` | README line «Kali Linux» in the Linux section; offensive tools that merely run on Kali still go to `Pentest/<area>` |
| Honeypot / приманки (Cowrie, T-Pot, OpenCanary, Canarytokens…) | `Security/Honeypots/` | defensive; README line «Приманки (honeypot)» in the Security section |
| Remote-desktop / remote-support apps (RustDesk, AnyDesk, TeamViewer, ScreenConnect) | `Apps/Remote-Access/` | the owner's own deployment of such tools is a private note — see below |
| Git, forges, CI, trackers | `VCS/Git/`, `VCS/GitHub/`, `VCS/GitLab/`, `VCS/Forgejo-Gitea/`, `VCS/CI/`, `VCS/Trackers/` (incl. the `Jira/` series) | a forge's own issues/CI features go to that forge's folder; README section «🔧 VCS и трекеры» |
| Big skill collections | `AI/Skills/<author>/` (`addyosmani/`, `mattpocock/`, `pstack/`) | single skills from other authors stay flat in `AI/Skills/` |
| Notes about one specific agent: Claude Code, Claude in Chrome, Claude Ship and derivatives of Claude Code; Codex CLI; Hermes Agent | `AI/Agents/Claude/`, `AI/Agents/Codex/`, `AI/Agents/Hermes/` | other agents, agent comparisons and round-ups stay flat in `AI/Agents/`; tooling around agents stays in `AI/Agents/Tooling/`. README lines «Claude Code», «Codex CLI», «Hermes Agent», «AI-агенты» |
| AI skills / MCP for reverse engineering | `Security/Reverse-Engineering/AI/` | classic RE tools one level up; README bullet goes in the «Реверс-инжиниринг / RE» line, not «Skills». Web-API reverse tools that generate clients stay in `AI/Agents/Tooling/` with a cross-link |
| Vulnerabilities in device firmware and hardware platforms (router Wi-Fi drivers, embedded stacks, chip-level bugs) | `Security/Vulns/Hardware/` | notes about a specific router model — its hardware, firmware options, flashing — stay in `Hardware/Routers/`; README line «CVE / прошивки устройств» |
| Temporary files that must sit inside the project | `temp/` | ignored by git as a whole (`/temp/`); not present after a fresh clone — `mkdir temp` |

When the owner requests a dedicated folder for a new agent, prepare a guide and a command cheat sheet with an embedded 2560×1440 poster. Reuse the poster generator under `Tools/`, put its output in `Cache/<Agent>/`, check the rendered image for clipping and add a catalogue line for the agent.

For device vulnerability notes, separate models confirmed by the researcher or vendor from models that merely share a hardware platform. Cite the evidence for each group and state the limits of any inference about stock firmware.

Before and after moving or renaming notes, check all local Markdown links across the vault. Compare unresolved targets and fix regressions. Resolve each outgoing link from the old location, then recalculate its path from the new one. Update every incoming link, including the README, sibling notes and Education notes. Ignore code examples such as the SCP link below.

**`Linux/Commands/` naming rule:** every note's filename is **exactly the system command name**, in its real case, plus `.md` — `rm.md`, `mv.md`, `lsof.md`, `curl.md`, `scp.md`. No descriptions, dashes or parentheses in the filename (this keeps quick-search by command instant). The descriptive title goes into the note's `# H1` and into the note's bullet in `README.md`. When adding a note there or renaming one, update every link to it by hand (percent-encode if needed).

**`Tools/` — vault tooling, not notes about tools:** scripts that *produce material for the vault itself* (poster/image/cheatsheet generators and similar helpers). One subfolder per tool: the script plus a `README.md` note (normal frontmatter, Russian) explaining what it builds, how to run it and its dependencies per platform. Generated output still goes to `Cache/`, mirroring the note it belongs to. Downloaded assets (fonts etc.) are cached outside the repo, never committed. Notes *about* third-party tools stay in their topic domains (`Apps/`, `AI/`, …).

- `Tools/claude-code-poster/poster.py` builds `Cache/Claude-Code/claude-code-cheatsheet-2560x1440.png` for `AI/Agents/Claude/Claude Code — шпаргалка команд.md`. Its design copies the original cheatsheet from https://t.me/bugnotfeature/27215 (header/body colors sampled from it). When the cheatsheet note changes, update `BLOCKS` in the script and regenerate the poster with it instead of drawing a new one by hand.
- `Tools/codex-cli-poster/poster.py` builds `Cache/Codex-CLI/codex-cli-cheatsheet-2560x1440.png` for `AI/Agents/Codex/Codex CLI — шпаргалка команд.md` with the same engine and design as claude-code-poster (blue `EXP` badge marks experimental/beta items). When the Codex cheatsheet changes, update `BLOCKS` there and regenerate.
- `Tools/hermes-poster/poster.py` builds `Cache/Hermes/hermes-cheatsheet-2560x1440.png` for `AI/Agents/Hermes/Hermes Agent — шпаргалка команд.md` with the same engine and design as claude-code-poster (base font size 20; a «Статус-бар» block instead of badges). When the Hermes cheatsheet changes, update `BLOCKS` there and regenerate.

Two special folders:

- `Templates/` — note skeletons inserted by Obsidian's Templates plugin (`Book`, `Course`, `Daily`, `Default`, `Planner`, `Reference`).
- `Cache/` — the **attachment folder** (`app.json: attachmentFolderPath = "Cache"`). All images/binaries live here, mirroring the note's path (e.g. images for `Network/IPTables.md` live in `Cache/Netfilter/`).

## Note conventions

Every content note starts with YAML frontmatter. The shared fields seen across the vault:

```yaml
---
создал заметку: 2025-09-28T01:07:00   # "created note" — ISO datetime; templates use {{date}} (YYYY-MM-DD)
author: WhiteK0T
tags:
  - APT
  - Linux
Источник:                              # "Source" — optional list of reference URLs
  - https://example.com
---
```

- **Tags** are declared in frontmatter and frequently *also* repeated as inline `#tag` lines at the bottom of the note. Tags are managed via the `tag-wrangler` plugin — keep tag names consistent (e.g. `#Пакетный_Менеджер`).
- **Internal links** are plain **Markdown links with relative paths**, not `[[wikilinks]]` — GitHub doesn't render wikilinks. Percent-encode spaces and non-ASCII (`[SCP](../../Commands/SCP.md)`, `SSH-Продвинутое%20руководство.md` → `%20` etc.). `app.json` has `alwaysUpdateLinks: true`, so renaming/moving a note via Obsidian fixes links — but when editing raw files, update links by hand.
- **No hand-made table of contents.** GitHub (kebab-case anchors) and Obsidian (literal heading text) use incompatible anchor schemes; rely on GitHub's ☰ outline and Obsidian's Outline panel.
- **Image embeds** reference files under `Cache/`. Both relative (`![alt](../../Cache/Netfilter/iptables-chain.jpg)`) and vault-absolute (`![](/Cache/JCF/.../example.png)`) forms appear; prefer the style already used in the file you are editing. Prefer your own summary plus a mermaid diagram over copying an article together with its pictures.
- Templates store the creation date via the `{{date}}` placeholder (format `YYYY-MM-DD`, configured in `.obsidian/templates.json`).

### Writing style for notes based on posts

- **Constructive, no debunking.** No "claim → ❌ verdict" tables and no «проверка — …» / «факты против хайпа» in the H1, the file name or the README bullet. Where a post is wrong or exaggerates, simply write the correct, verified facts (a short «уточнение» is fine). Fact-checking itself stays (clone, API, code); only the presentation changes. Legal and security warnings that matter are not debunking — keep them.
- **Weak or duplicate material:** if the post is thin or the vault already has a better note, prepare the note but **ask the owner before committing** (and offer to extend the existing note instead).

### Security notes

- **Lead with the subject.** Explain what happened, who is affected and what is at stake. For a tool or guide, start with the problem it solves, who can use it and its limits. Skip everyday analogies and general protocol tutorials. Give technical background only where it explains the risk or a protective measure.
- **Preserve the source's logic and depth.** When the owner supplies the text, edit it sparingly. Link the original article, verify claims against primary sources and date the check of changing facts such as patch availability. Correct errors and outdated facts in place. Mark substantial additions within the relevant section, e.g. `**Дополнение. Проверка после обновления**`.
- **Distinguish levels of evidence.** Separate possible impact, results demonstrated by researchers and confirmed exploitation in the wild. Attribute each claim and state what remains unknown.

#### Detailed vulnerability writeups

Use [NFS2ROOT (CVE-2026-99362)](Security/Vulns/Linux/CVE/CVE-2026-99362%20%E2%80%94%20NFS2ROOT%2C%20%D1%83%D0%B4%D0%B0%D0%BB%D1%91%D0%BD%D0%BD%D0%BE%D0%B5%20%D0%BF%D0%BE%D0%BB%D1%83%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%20root%20%D1%87%D0%B5%D1%80%D0%B5%D0%B7%20NFS-%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%20%D1%8F%D0%B4%D1%80%D0%B0%20Linux.md) as the model. The outline is flexible. Merge related sections and omit inapplicable ones. Keep incident reports, tool notes, digests and short advisories in a format suited to the material.

1. **Об уязвимости …** Open with 3–5 short paragraphs covering the disclosure date, name and CVE if assigned, affected component, consequences, access requirements and affected systems. Identify configurations known to be outside the scope. When a CVSS score is available, give its version, score, severity and source.
2. **Техническая суть и последствия.** Explain the cause, then describe what researchers demonstrated and under which conditions.
3. **Затронутые системы и условия риска.** Explain how to check the running version, enabled components, configuration and required access. Show how to interpret the results.
4. **Исправленные версии.** List the first fixed release per affected upstream branch where known. Keep distribution packages, backports and firmware revisions separate.
5. **Рекомендации по защите.** Give the permanent fix, temporary mitigations and their limits, potential downtime or loss of functionality, and checks that confirm both remediation and normal operation.
6. **Статус исправлений у поставщиков.** Cite dated vendor advisories or trackers for relevant products and release channels. Flag unconfirmed status explicitly.
7. **Вывод, связанные заметки и источники.** Close with the priority action, relevant internal links and primary sources.

Include a timeline, detection guidance or the role of AI only when relevant and supported by evidence.

### Video notes

For notes summarizing a video or talk:
- `Источник`: the video URL first, then the channel URL, then other references — **never** a local file path.
- First paragraph: the video title linked to the video, the channel name linked to the channel; if the owner gives a local copy, add `([локальная копия](file:///…))` after the date/duration.
- «🔗 Ссылки» section: `- Видео: <url>`, `- Канал «…»: <url>`, and, only if a local copy exists, `- Локальная копия видео: [<plain path>](file://<percent-encoded path>)` (encode with `urllib.parse.quote(path, safe='/')`).
- Ask for the video/channel URLs if unknown rather than guessing.
- Use a supplied local video path as given. Check whether it exists only if the owner asks.

### Code examples

When a note contains code examples, write them in **Java first (primary, most polished)**, then **Python, JavaScript, Go, Rust, Bash** — skip a language only when it genuinely can't be done, and say so next to the example. Keep the same behaviour across languages so the versions can be compared.

- Hide every example (code, JSON, curl) in `<details><summary>…</summary>` with a blank line after `<summary>`.
- **Run every version before committing** — a scripted fake server or a stub binary is a cheap way to test without real credentials. Build the note from a template that pulls in the tested files, then extract the code from the built note and run the tests again.
- Environment variables in examples must not start with `CLAUDE_` (Claude Code sets e.g. `CLAUDE_EFFORT`, which silently overrides defaults).

## Private and encrypted content

- **`Network/Tunnels/**` is git-crypt encrypted** (`.gitattributes`). Notes there reach GitHub as ciphertext and don't render, so **never add README bullets** for them. Before pushing, check that the file really is encrypted: `git-crypt status <file>` → `encrypted`, and the staged blob starts with `\0GITCRYPT\0` (`git cat-file -p :<path> | head -c 16 | od -c`). git-crypt does not hide file names or commit messages.
- **Notes about the owner's real infrastructure** (hosts, IPs, open ports and services, remote-access setup, keys, configs) **never go to GitHub.** Leave the note where it is, add **one exact-path line** (with a leading `/`) to `.gitignore`, verify with `git check-ignore -v <file>`. Don't use git-crypt for these. Never copy real IPs/hostnames/keys into public notes — use placeholders such as `<IP-VPS>`; a sanitized general note can be written separately.
- While such a private file sits in the tree, stage **explicit files**, not `git add -A`, and check `git status` before committing.
- Use placeholders for the owner's real IP addresses, hostnames and keys in agent memory as well. Keep personal memory files out of Git.

## Target systems (platform coverage)

For installation, packages, services and other OS-specific setup, **cover all relevant platforms below** using their native tools.

| Система | Менеджер пакетов / приём | Службы | Примечания |
| :--- | :--- | :--- | :--- |
| **Gentoo** | Portage: `emerge`, USE-флаги в `/etc/portage/package.use/`, маски | **OpenRC** (`rc-update`, `rc-service`; `/etc/conf.d/*`) | учитывать USE-флаги и маски пакетов |
| **Debian / Ubuntu** | `apt` / `dpkg`, официальные PPA | systemd | папка заметок `Linux/Debian-Ubuntu/` |
| **Arch** | `pacman`, AUR (`yay`/`paru`) | systemd | различать пакеты официальных репозиториев и AUR |
| **Entware** | `opkg` на роутерах/embedded | init-скрипты Entware / `/opt/etc/init.d/` | ARM (`armv7`/`aarch64`), **урезанный репозиторий**: тяжёлых десктоп-пакетов (Qt и т.п.) часто нет → предлагай лёгкие аналоги. Если Entware и USB уже настроены, пропустить их установку |

Guidance: if a platform is genuinely irrelevant to a note, it may be omitted, but prefer covering those that apply. For Entware always sanity-check that the package actually exists for the router's ARM arch before recommending it (the repo is much smaller than a desktop distro's).

**Checking Entware packages.** Check the target architecture and configured feeds, including extra feeds in `/opt/etc/opkg.conf`. Entware renames packages with suffixes, so an exact-name grep gives **false "not available" claims**:

| Searched | Real name |
| :--- | :--- |
| `unbound` | `unbound-daemon` (+ `-control`, `-anchor`, `-checkconf`, `-host`) |
| `nginx` | `nginx-ssl` (+ `nginx-mod-*`) |
| `sing-box` | `sing-box-go` |
| `wget` | `wget-ssl` |

`-daemon` = the service itself, `-ssl` = TLS build, `-go` = Go build, `_nohf` = no-hard-float variant (for `armv7sf` take the plain one). Before writing that a package is unavailable, grep the feed's `Packages` **by substring** (`grep -i '^Package:.*<stem>'`). The same rule applies to the AUR and to Gentoo package names (also check overlays such as `gentoo-zh`, `guru`).

## Git workflow

- The repo's git identity is set in the **local** repo config; never run `git config --global`.
- Write concise Russian commit subjects in the form `Раздел/Подраздел: тема, связанные изменения`. Use the relevant domain or subdomain, e.g. `Design: awesome-design-md, перекрёстные ссылки и раздел Design в README` or `AI/ProxyLLM: LiteLLM — виртуальные ключи и бюджеты`. Mention only actual changes. Omit «добавить заметку», the final period and any `Co-Authored-By` trailer.
- **One commit per note** when several notes are requested.
- When a requested public note or an edit to one is ready and checked, **commit it automatically, then run `git pull --rebase` and `git push`** without asking. Include its related catalogue and cross-link changes. Keep unrelated work out of the commit.
- «Не коммить» or «сначала посмотрю» means leave the changes for review until explicitly told to commit. «Не пушь» means commit locally and stop before pull/push. Ask before committing weak or duplicate material. Keep private infrastructure notes local and verify encryption for `Network/Tunnels/**` as described above. This automation only covers note work. Questions, diagnostics and changes to project settings do not trigger it.
- `git pull --rebase` is needed because CI often adds a commit: the **note-count badge in `README.md` is generated by a GitHub Action** (`chore: update note count badge [skip ci]`). Never edit that badge line by hand and never include it in a commit.
- Use only the owner's forwarded SSH agent for this repository. Before pull/push, check the current session's effective SSH agent and availability of the repository key. Never assume a fixed socket path or copy private keys to a server. If the agent or key is unavailable, or the push is refused, keep the commit local, stop and tell the owner what happened.
- After a successful push, compare the local commit with the live remote branch tip. If CI has already advanced the branch, check whether the pushed commit is in its history and report the difference.
- On «статус», report the branch, working tree and index changes, latest commit (short hash and subject) and synchronization with the upstream branch. If only a cached remote reference is available, say so.
- When adding a note, add its bullet to the matching category of the `README.md` catalogue (except encrypted `Network/Tunnels/**` notes).

## Plugins in use

Community plugins (`.obsidian/community-plugins.json`): `dataview`, `tag-wrangler`, plus `calendar` and `obsidian-kanban` present under `.obsidian/plugins/`. `Dataview` means some notes may contain `dataview` query blocks that render from frontmatter fields — preserve frontmatter field names so those queries keep working. `Obsidian Base Settings.md` documents the broader intended plugin/setup list.
