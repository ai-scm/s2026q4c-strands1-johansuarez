import os

import requests
from dotenv import load_dotenv


load_dotenv()


def generate_embeddings(
    texts: list[str],
    is_query: bool = False
) -> list[list[float]]:

    host = os.getenv(
        "OLLAMA_HOST",
        "http://localhost:11434"
    ).rstrip("/")

    model = os.getenv(
        "OLLAMA_EMBEDDING_MODEL",
        "nomic-embed-text"
    )

    prefix = (
        "search_query: "
        if is_query
        else "search_document: "
    )

    response = requests.post(
        f"{host}/api/embed",
        json={
            "model": model,
            "input": [
                prefix + text for text in texts
            ]
        },
        timeout=120
    )

    response.raise_for_status()

    return response.json()["embeddings"]