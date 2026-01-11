import os

from agent_framework.devui import serve
from agent_framework.openai import OpenAIResponsesClient
from dotenv import load_dotenv

load_dotenv()

agent = OpenAIResponsesClient(
    model_id=os.environ.get("OPENAI_MODEL", "gpt-4o"),
    api_key=os.environ.get("OPENAI_API_KEY"),
).create_agent(
    name="HaikuBot",
    instructions="You are an upbeat assistant that writes beautifully.",
)

if __name__ == "__main__":
    serve([agent])
