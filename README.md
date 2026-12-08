# AutoGen Weather News Agent

A small AutoGen AgentChat project that asks for a city, searches DuckDuckGo news for recent weather coverage, and summarizes the results in exactly three short lines.

## Requirements

- Python 3.10 or later
- An OpenAI API key
- Internet access for package installation and news search

## Setup on Windows

Open Command Prompt in this project folder and create a virtual environment:

```cmd
python -m venv venv
venv\Scripts\activate.bat
```

Install the packages:

```cmd
python -m pip install -U "autogen-agentchat" "autogen-ext[openai]" python-dotenv ddgs
```

Create a `.env` file in the project root and add your API key:

```text
OPENAI_API_KEY=your_actual_key_here
```

Keep the key private. The `.gitignore` file excludes `.env`, `venv/`, and `__pycache__/` from Git.

## Run

With the virtual environment active, run:

```cmd
python weather_news.py
```

Enter a city when prompted. The agent calls `search_weather_news` and uses AutoGen's tool reflection to turn the search results into a three-line answer.

## How it works

- `search_weather_news(city: str) -> str` uses `DDGS().news()` to find up to five news results for `"<city> weather today"`.
- The function name, type hint, and docstring describe the tool to AutoGen.
- `reflect_on_tool_use=True` asks the model to summarize the tool output.
- The model client is closed after the run.

This project searches news coverage; it is not a dedicated weather service and does not guarantee live observations or forecasts.

## Example

```text
Which city? Chennai
```

The terminal shows the tool call and then the agent's three-line summary. Results vary as news coverage changes.

## GitHub

Keep `weather_news.py`, `.gitignore`, and this `README.md` in the repository root. Do not commit `.env` or the `venv/` directory.
