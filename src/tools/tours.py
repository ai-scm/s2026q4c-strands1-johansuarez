from strands import tool

from src.rag.embeddings import generate_embeddings
from src.rag.vector_store import get_collection


@tool
def retrieve_tours(query: str) -> dict:
    """Search the company's internal tour operator directory.

    Use this tool for questions about tour operators,
    local activities, excursions and company services.

    Args:
        query: Detailed search query in English,
            including the destination and activity.
    """
    print(f"[Tool] retrieve_tours: {query}")

    try:
        collection = get_collection()

        count = collection.count()

        if count == 0:
            return {
                "error": "Knowledge base is empty."
            }

        embedding = generate_embeddings(
            [query],
            is_query=True
        )

        results = collection.query(
            query_embeddings=embedding,
            n_results=min(3, count),
            include=[
                "documents",
                "metadatas",
                "distances"
            ]
        )

        matches = []

        for document, metadata, distance in zip(
            results["documents"][0],
            results["metadatas"][0],
            results["distances"][0]
        ):
            matches.append({
                "content": document,
                "source": metadata["source"],
                "distance": float(distance)
            })

        return {
            "query": query,
            "results": matches,
            "simulated": True
        }

    except Exception as error:
        print(f"[RAG] Error: {error}")

        return {
            "error": "Unable to search the knowledge base."
        }