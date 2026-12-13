# app/rag/ingestion.py

import os

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.vectorstores import InMemoryVectorStore

from langchain_google_genai import GoogleGenerativeAIEmbeddings


embeddings = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-001",
    vertexai=True,
    project=os.environ["GOOGLE_CLOUD_PROJECT"],
    location=os.environ["GOOGLE_CLOUD_LOCATION"],
)

vector_store = InMemoryVectorStore(embeddings)


def index_document(
    text: str, document_id: str, company: str, allowed_groups: list[str]
):

    document = Document(
        page_content=text,
        metadata={
            "document_id": document_id,
            "company": company,
            "acl_groups": allowed_groups,
        },
    )

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000, chunk_overlap=150, add_start_index=True
    )

    chunks = splitter.split_documents([document])

    vector_store.add_documents(chunks)

    return len(chunks)
