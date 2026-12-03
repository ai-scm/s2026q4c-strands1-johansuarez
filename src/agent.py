import os

from dotenv import load_dotenv
from strands import Agent
from strands.models.ollama import OllamaModel

from src.prompts import TRAVEL_AGENT_PROMPT
from src.tools.flights import flight_search
from src.tools.weather import weather_forecast
from src.tools.tours import retrieve_tours


load_dotenv()


def create_agent(
    messages: list | None = None
) -> Agent:

    model = OllamaModel(
        host=os.getenv(
            "OLLAMA_HOST",
            "http://localhost:11434"
        ),
        model_id=os.environ["OLLAMA_MODEL"]
    )

    return Agent(
        model=model,
        system_prompt=TRAVEL_AGENT_PROMPT,
        tools=[
            flight_search,
            weather_forecast,
            retrieve_tours
        ],
        messages=messages or [],
        callback_handler=None
    )