# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository scope

Single-file demo of the Claude Agent SDK. The only source file is `helloagent.py`, which issues one `query()` against `claude_agent_sdk` and prints the final `ResultMessage`. There is no build system, test suite, lint config, or package manifest — treat the repo as a scratchpad for SDK experiments rather than a library or application.

## Running

```powershell
python helloagent.py
```

The script depends on the `claude_agent_sdk` Python package; install it with `pip install claude-agent-sdk` if the import fails. It also requires whatever authentication the SDK expects in the local environment (typically `ANTHROPIC_API_KEY` or an active Claude Code login).

## Agent invocation shape

`helloagent.py` is the reference pattern to copy when adding new demos:

- Uses `query(prompt=..., options=ClaudeAgentOptions(...))` and iterates the async generator.
- `allowed_tools` is an explicit allowlist — adding capabilities (Edit, Write, Bash) requires extending this list.
- `max_turns` caps the agent loop; bump it for multi-step tasks.
- The loop short-circuits on the first `ResultMessage`. Other message types (assistant text, tool calls) are currently discarded — handle them explicitly if a new demo needs to observe intermediate output.
