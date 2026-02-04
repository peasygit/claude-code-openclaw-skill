---
name: claude-code-openclaw-skill
description: "Integrate Claude Code capabilities into OpenClaw workflows. Use when the user needs code generation, repository editing, or automation driven by Claude Code features."
---

# Claude Code — OpenClaw Skill

Purpose
- Provide wrapper scripts and references so OpenClaw agents can prepare requests to Claude Code, summarise its features, and run example workflows.

When to use
- User asks to generate or modify code using Claude Code workflows, or requests guidance how to use the Claude Code CLI/API in CI/IDEs.

Included resources
- references/claude-code-summary.md — extracted highlights & quickstart commands from https://code.claude.com/docs
- scripts/claude_code_request.py — example script to prepare CLI/API invocations (user must supply API key or use local claude CLI)
- assets/examples/ — example payloads and sample responses

Security note
- This skill includes guidance and example scripts only. Do NOT store real API keys in the repository. Use environment variables or OpenClaw secret storage where available.
