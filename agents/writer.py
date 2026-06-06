import os
from dotenv import load_dotenv
from langchain_nvidia_ai_endpoints import ChatNVIDIA
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
llm = ChatNVIDIA(model="meta/llama-3.1-8b-instruct", max_tokens=4096)

prompt = PromptTemplate(
    template="""
You are a professional movie writer.

Convert the following outline into a detailed story.

Outline:
{outline}
""",
    input_variables=["outline"]
)

writer_chain = prompt | llm | StrOutputParser()


def writer_agent(outline):

    return writer_chain.invoke(
        {
            "outline": outline
        }
    )
