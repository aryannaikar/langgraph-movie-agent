import os
from dotenv import load_dotenv
from langchain_nvidia_ai_endpoints import ChatNVIDIA
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
llm = ChatNVIDIA(model="meta/llama-3.1-8b-instruct", max_tokens=4096)

prompt = PromptTemplate(
    template="""
You are a movie critic.

Review BOTH the story and casting.

Return EXACTLY:

Score: X

Review:
your feedback

CAST:
{characters}

STORY:
{story}
""",
    input_variables=["story", "characters"]
)

critic_chain = prompt | llm | StrOutputParser()


def critic_agent(story, characters):

    return critic_chain.invoke(
        {
            "story": story,
            "characters": characters
        }
    )
