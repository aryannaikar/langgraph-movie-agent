import os
from dotenv import load_dotenv
from langchain_nvidia_ai_endpoints import ChatNVIDIA
from tools.search_tool import search_tool

load_dotenv()
llm = ChatNVIDIA(model="meta/llama-3.1-8b-instruct", max_tokens=4096)


def actor_search(role):

    query = (
        f"best bollywood actor for {role} role"
    )

    results = search_tool(query)

    prompt = f"""
Role:
{role}

Search Results:
{results}

Choose ONE actor.

Return ONLY actor name.
"""

    response = llm.invoke(prompt)

    return response.content.strip()


def character_agent(outline):

    prompt = f"""
Based on this movie outline,
identify exactly 3 important roles.

Return ONLY role names.

Example:

Hero
Scientist
AI Villain

Outline:
{outline}
"""

    response = llm.invoke(prompt)

    roles = []

    for line in response.content.split("\n"):

        line = line.strip()

        if not line:
            continue

        if line.lower().startswith("here"):
            continue

        line = line.replace("1.", "")
        line = line.replace("2.", "")
        line = line.replace("3.", "")

        roles.append(line.strip())

    roles = roles[:3]

    cast = []

    for role in roles:

        actor = actor_search(role)

        cast.append(
            f"{role} -> {actor}"
        )

    return "\n".join(cast)
