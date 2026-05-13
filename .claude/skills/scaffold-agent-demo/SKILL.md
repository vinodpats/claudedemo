---
name: scaffold-agent-demo
description: Create a new Claude Agent SDK demo script in this repo, following the helloagent.py pattern (async query loop, ClaudeAgentOptions, ResultMessage short-circuit). Use when the user asks to add another agent, try a new prompt/toolset, or build a variant of helloagent.py.
---

# scaffold-agent-demo

Use this skill when the user wants a new standalone Python script that exercises the Claude Agent SDK in this repo. The existing reference is `helloagent.py`.

## Steps

1. Confirm the demo's intent with the user if not stated: **prompt**, **system prompt**, **tools needed**, **max_turns**.
2. Pick a filename in the repo root, kebab-case-ish: e.g. `summarize-readme.py`, `find-todos.py`. Do not nest under a package.
3. Write the script using the template below. Keep it a single file. Do not add a requirements file, tests, or CLI args unless the user asks.
4. Only widen `allowed_tools` to what the demo actually needs. Adding `Edit`/`Write`/`Bash` is a real capability grant — call it out to the user before doing so.
5. Tell the user how to run it: `python <filename>.py`.

## Template

```python
import asyncio
from claude_agent_sdk import query, ResultMessage, ClaudeAgentOptions


async def main():
    async for message in query(
        prompt="<TASK PROMPT>",
        options=ClaudeAgentOptions(
            system_prompt="<ROLE / PERSONA>",
            permission_mode="default",
            allowed_tools=["Read", "Glob", "Grep"],
            cwd="./",
            max_turns=2,
            effort="medium",
        ),
    ):
        if isinstance(message, ResultMessage):
            print(message.result)
            break


asyncio.run(main())
```

## Notes

- The loop short-circuits on the first `ResultMessage` — intermediate assistant text and tool calls are dropped. If the demo needs to observe those, branch on the other message types before the `ResultMessage` check instead of adding logging after the loop.
- `max_turns=2` is fine for one-shot demos. Multi-step tasks (search → read → answer) usually need 4–6.
- `effort="medium"` is the default sweet spot. Bump to `"high"` only for genuinely hard reasoning tasks.
- `permission_mode="default"` will prompt for any tool outside `allowed_tools`. Use `"acceptEdits"` only if the demo's whole point is autonomous editing.
