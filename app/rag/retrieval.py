# app/rag/retrieval.py

from app.rag.ingestion import vector_store


def retrieve_documents(question: str, user_groups: list[str], k: int = 5):

    authorized_groups = set(user_groups)

    # For this demo, filtering is applied in the vector store query.
    results = vector_store.similarity_search(
        question,
        k=20,
        filter=lambda doc: bool(
            authorized_groups.intersection(doc.metadata.get("acl_groups", []))
        ),
    )

    return results[:k]
