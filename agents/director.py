import os
from dotenv import load_dotenv
from langchain_nvidia_ai_endpoints import ChatNVIDIA
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
llm = ChatNVIDIA(model="meta/llama-3.1-8b-instruct", max_tokens=4096)

prompt = PromptTemplate(
    template="""
You are an expert movie director.

Create a movie outline with 4-5 scenes.

Movie Idea:
{idea}
""",
    input_variables=["idea"]
)

director_chain = prompt | llm | StrOutputParser()


def director_agent(user_prompt):
    return director_chain.invoke(
        {
            "idea": user_prompt
        }
    )
