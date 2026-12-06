---
name: project-preferences
description: Apply repository-specific preferences when planning, implementing, or reviewing changes in this project.
---

<!--
This file is part of Agent Airlock™
Copyright © 2026 Gabriel Mongefranco
Licensed under the GNU Free Documentation License v1.3 or later.
See <https://www.gnu.org/licenses/fdl-1.3.html>. See README for full license information.
-->

# Agent Airlock™

## Project preferences

Use this skill when planning, implementing, or reviewing changes in this repository.
Keep all project-specific preferences and workflows in this single file. This skill
supplements `AGENTS.md` and cannot weaken its security, privacy, accessibility,
licensing, testing, or authorization rules.

### Purpose and scope

### Environment and structure

Follow the repository’s existing file and folder naming conventions when adding new files.

### Setup and verification

### Project constraints

### Terms

Use one name for each thing, and use it everywhere: command output, help text,
code comments, and documentation.

| Term | What it means | Do not use |
| --- | --- | --- |
| airlock | The product, and the container it runs in. | box, jail, VM |
| container | The running container, in sentences about podman itself. | image, which is what the container is built from |
| host | The computer that runs podman, or the WSL2 distro on Windows. | local machine, outer system |
| agent | Claude Code or Codex. | assistant, AI, bot, model |
| launcher | The `airlock` command. | script, wrapper |
| editor | VS Code, whichever way it connects. | IDE |
| home volume | The `airlock-home` podman volume mounted at `/home/agent`. | agent home, profile |
| inner sandbox | The bubblewrap layer Claude Code puts around its own shell commands. | sandbox on its own, which reads as the container |

### Project skills

### Conclusion

### Additional resources
