from typing import TypedDict
import re

from langgraph.graph import (
    StateGraph,
    END
)

from agents.director import director_agent
from agents.writer import writer_agent
from agents.editor import editor_agent
from agents.critic import critic_agent
from agents.character import character_agent


class MovieState(TypedDict):
    idea: str
    outline: str
    story: str
    characters: str
    review: str
    score: int
    retry_count: int
    final_story: str


def decide_next(state):

    if state["score"] >= 8:
        return END

    if state["retry_count"] >= 3:
        return END

    return "editor"


def director_node(state):

    outline = director_agent(
        state["idea"]
    )

    print("\n===== DIRECTOR =====\n")

    return {
        "outline": outline
    }


def writer_node(state):

    story = writer_agent(
        state["outline"]
    )

    print("\n===== WRITER =====\n")

    return {
        "story": story
    }


def character_node(state):

    characters = character_agent(
        state["outline"]
    )

    print("\n===== CHARACTER =====\n")

    return {
        "characters": characters
    }


def critic_node(state):

    review = critic_agent(
        state["story"],
        state["characters"]
    )

    match = re.search(
        r"Score:\s*(\d+)",
        review
    )

    score = (
        int(match.group(1))
        if match
        else 5
    )

    print(
        f"\n===== CRITIC =====\nScore: {score}\n"
    )

    return {
        "review": review,
        "score": score,
        "final_story": state["story"]
    }


def editor_node(state):

    improved_story = editor_agent(
        state["story"],
        state["review"]
    )

    print(
        "\n===== EDITOR =====\n"
    )

    return {
        "story": improved_story,
        "retry_count":
        state["retry_count"] + 1
    }


workflow = StateGraph(
    MovieState
)

workflow.add_node(
    "director",
    director_node
)

workflow.add_node(
    "writer",
    writer_node
)

workflow.add_node(
    "character",
    character_node
)

workflow.add_node(
    "critic",
    critic_node
)

workflow.add_node(
    "editor",
    editor_node
)

workflow.set_entry_point(
    "director"
)

workflow.add_edge(
    "director",
    "writer"
)

workflow.add_edge(
    "writer",
    "character"
)

workflow.add_edge(
    "character",
    "critic"
)

workflow.add_conditional_edges(
    "critic",
    decide_next,
    {
        "editor": "editor",
        END: END
    }
)

workflow.add_edge(
    "editor",
    "critic"
)

graph = workflow.compile()