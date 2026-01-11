import asyncio
import os

from agent_framework.openai import OpenAIResponsesClient
from dotenv import load_dotenv


async def main():
    load_dotenv()
    # Initialize a chat agent with OpenAI Responses
    agent = OpenAIResponsesClient(
        model_id=os.environ.get("OPENAI_MODEL", "gpt-4o"),
        api_key=os.environ.get("OPENAI_API_KEY"),
    ).create_agent(
        name="HaikuBot",
        instructions="You are an upbeat assistant that writes beautifully.",
    )

    print(await agent.run("Write a haiku about Microsoft Agent Framework."))


if __name__ == "__main__":
    asyncio.run(main())
