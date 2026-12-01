import os
from typing import List
from langchain_core.embeddings import Embeddings
from groq import Groq

class GroqEmbeddings(Embeddings):
    def __init__(self, model: str = "nomic-embed-text-v1.5"):
        self.client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
        self.model = model

    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        # Groq supports batch processing, but we'll do one by one for simplicity
        embeddings = []
        for text in texts:
            response = self.client.embeddings.create(
                input=text,
                model=self.model
            )
            embeddings.append(response.data[0].embedding)
        return embeddings

    def embed_query(self, text: str) -> List[float]:
        response = self.client.embeddings.create(
            input=text,
            model=self.model
        )
        return response.data[0].embedding