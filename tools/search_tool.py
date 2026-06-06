import os

from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()

client = TavilyClient(
    api_key=os.getenv(
        "TAVILY_API_KEY"
    )
)


def search_tool(query):

    result = client.search(
        query=query,
        max_results=3
    )

    summaries = []

    for item in result["results"]:

        summaries.append(
            f"""
Title: {item['title']}

Content:
{item['content']}
"""
        )

    return "\n".join(
        summaries
    )