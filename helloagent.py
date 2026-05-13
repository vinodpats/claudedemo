import asyncio
from claude_agent_sdk import query, ResultMessage, ClaudeAgentOptions


async def main():
    async for message in query(
        prompt="What files are in this directory?",
        options=ClaudeAgentOptions(
            system_prompt="You are a helpful file explorer.",
            permission_mode="default",
            allowed_tools=["Read", "Glob", "Grep"],
            cwd="./",
            max_turns=2,
            skills="all", 
            effort="medium",
        ),
    ):
        
        if isinstance(message, ResultMessage):
            print(message.result)
            break


asyncio.run(main())