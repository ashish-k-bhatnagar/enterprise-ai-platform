# app/gateway/model_router.py

import os

from langchain_google_genai import ChatGoogleGenerativeAI


def create_gemini_model(model_name: str = "gemini-3.5-flash", temperature: float = 0.0):
    required = ["GOOGLE_CLOUD_PROJECT", "GOOGLE_CLOUD_LOCATION"]

    for key in required:
        if not os.getenv(key):
            raise RuntimeError(f"Missing configuration: {key}")

    return ChatGoogleGenerativeAI(
        model=model_name,
        vertexai=True,
        project=os.environ["GOOGLE_CLOUD_PROJECT"],
        location=os.environ["GOOGLE_CLOUD_LOCATION"],
        temperature=temperature,
        max_retries=2,
    )


llm = create_gemini_model()
