"""AutoGen agent that summarizes today's weather news for a city."""

import asyncio
import os

from ddgs import DDGS
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient
from dotenv import load_dotenv


def search_weather_news(city: str) -> str:
    """Search recent news articles about today's weather in the given city."""
    results = DDGS().news(query=f"{city} weather today", max_results=5)
    if not results:
        return f"No recent weather news found for {city}."

    # Keep the tool result focused so the agent can summarize relevant sources.
    return "\n".join(
        f"{item.get('title', 'Untitled')}: {item.get('body', '')}"
        for item in results
    )


async def main() -> None:
    load_dotenv()
    city = input("Which city? ").strip()
    if not city:
        raise ValueError("Please enter a city name.")

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("Set OPENAI_API_KEY in your environment before running.")

    model_client = OpenAIChatCompletionClient(
        model="gpt-4o-mini",
        api_key=api_key,
    )
    agent = AssistantAgent(
        name="weather_news",
        model_client=model_client,
        tools=[search_weather_news],
        system_message=(
            "You report recent weather news for the city the user asks about. "
            "Use the search_weather_news tool for the requested city. "
            "Summarize only what the search results support. Reply in exactly "
            "3 short lines, with no heading, bullets, or extra commentary."
        ),
        reflect_on_tool_use=True,
    )
    try:
        await Console(agent.run_stream(task=f"Find today's weather news for {city}."))
    finally:
        await model_client.close()


if __name__ == "__main__":
    asyncio.run(main())
