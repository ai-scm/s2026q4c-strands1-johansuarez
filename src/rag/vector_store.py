import os
import re
from pathlib import Path

import chromadb
from chromadb.config import Settings
from dotenv import load_dotenv

from src.rag.embeddings import generate_embeddings


load_dotenv()

ROOT_DIR = Path(__file__).resolve().parents[2]


def get_collection():
    path = ROOT_DIR / os.getenv(
        "CHROMA_PATH",
        "storage/chroma"
    )

    client = chromadb.PersistentClient(
        path=str(path),
        settings=Settings(
            anonymized_telemetry=False
        )
    )

    return client.get_or_create_collection(
        name=os.getenv(
            "CHROMA_COLLECTION",
            "travel-knowledge"
        ),
        embedding_function=None,
        configuration={
            "hnsw": {"space": "cosine"}
        }
    )


def split_document(text: str) -> list[str]:
    sections = re.split(
        r"(?m)^###\s+",
        text
    )

    return [
        section.strip()
        for section in sections[1:]
        if section.strip()
    ]


def index_documents():
    knowledge_path = ROOT_DIR / os.getenv(
        "KNOWLEDGE_PATH",
        "data/knowledge"
    )

    ids = []
    documents = []
    metadatas = []

    for file in sorted(knowledge_path.glob("*.txt")):

        text = file.read_text(encoding="utf-8")
        chunks = split_document(text)

        for index, chunk in enumerate(chunks):

            ids.append(f"{file.name}:{index}")
            documents.append(chunk)

            metadatas.append({
                "source": file.name,
                "chunk": index
            })

    if not documents:
        raise ValueError(
            "No knowledge documents found."
        )

    embeddings = generate_embeddings(documents)

    collection = get_collection()

    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

    # Remove obsolete records from previous indexing
    existing_ids = collection.get(
        include=[]
    )["ids"]

    obsolete_ids = list(
        set(existing_ids) - set(ids)
    )

    if obsolete_ids:
        collection.delete(ids=obsolete_ids)

    print(f"[RAG] Documents indexed: {len(documents)}")
    print(f"[RAG] Collection: {collection.name}")
    print(f"[RAG] Total records: {collection.count()}")


if __name__ == "__main__":
    index_documents()