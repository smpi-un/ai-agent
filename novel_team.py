import os

from agent_framework import ConcurrentBuilder, SequentialBuilder, WorkflowAgent
from agent_framework.devui import serve
from agent_framework.openai import OpenAIResponsesClient
from dotenv import load_dotenv

load_dotenv()

model = os.environ.get("OPENAI_MODEL", "gpt-4o")
api_key = os.environ.get("OPENAI_API_KEY")


def create_agent(name, instructions):
    return OpenAIResponsesClient(
        model_id=model,
        api_key=api_key,
    ).create_agent(
        name=name,
        instructions=instructions,
    )


# Define the team members
writer = create_agent(
    "Writer",
    "You are a creative writer. Your job is to write the story content based on the input concept.",
)
editor = create_agent(
    "Editor",
    "You are a strict editor. Review the writer's work for plot holes and grammar. "
    "Rewrite or refine the story as needed.",
)
titler = create_agent(
    "Titler",
    "You are creative at naming. Read the story and create catchy titles.",
)
copywriter = create_agent(
    "Copywriter",
    "You are a marketing copywriter. Read the story and write a catchy obi (book band) string.",
)
marketer = create_agent(
    "Marketer",
    "You are a marketing strategist. Read the story and define the target audience and promotion strategy.",
)

# Build the workflows

# 3. Marketing Phase (Parallel)
# Titler, Copywriter, and Marketer work exactly at the same time on the output from the Editor
marketing_workflow = ConcurrentBuilder().participants([titler, copywriter, marketer]).build()

# Wrap the marketing workflow in an agent so it can be used in the main workflow
marketing_agent = WorkflowAgent(
    workflow=marketing_workflow,
    name="MarketingGroup",
    description="A group of marketing specialists including Titler, Copywriter, and Marketer.",
)

# Main Workflow (Sequential)
# Writer -> Editor -> Marketing Phase
main_workflow = SequentialBuilder().participants([writer, editor, marketing_agent]).build()

if __name__ == "__main__":
    # Serve the main workflow
    serve([main_workflow])
