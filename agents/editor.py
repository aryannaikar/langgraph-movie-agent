import os
from dotenv import load_dotenv
from langchain_nvidia_ai_endpoints import ChatNVIDIA
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
llm = ChatNVIDIA(model="meta/llama-3.1-8b-instruct", max_tokens=4096)

prompt = PromptTemplate(
    template="""
You are a professional movie editor.

Improve the story using the critic feedback.

STORY:
{story}

CRITIC REVIEW:
{review}

Instructions:
- Fix plot holes
- Improve weak characters
- Strengthen ending
- Keep original structure
- Return only improved story
""",
    input_variables=["story", "review"]
)

editor_chain = prompt | llm | StrOutputParser()


def editor_agent(story, review):

    return editor_chain.invoke(
        {
            "story": story,
            "review": review
        }
    )
