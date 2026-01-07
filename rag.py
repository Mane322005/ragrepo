import os
import faiss
import pickle
import numpy as np
from sentence_transformers import SentenceTransformer
from openai import OpenAI

# OpenRouter client
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    default_headers={
        "HTTP-Referer": "http://localhost:8501",
        "X-Title": "Mini-RAG-Construction-App"
    }
)

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Load vector store
index = faiss.read_index("vector_store/index.faiss")
chunks = pickle.load(open("vector_store/chunks.pkl", "rb"))

def retrieve_chunks(query, top_k=3):
    """
    Retrieve top-k relevant document chunks using semantic similarity
    """
    query_embedding = model.encode([query])
    _, indices = index.search(np.array(query_embedding), top_k)
    return [chunks[i] for i in indices[0]]

def generate_answer(query, context):
    """
    Generate answer strictly from retrieved context
    """
    prompt = f"""
Answer ONLY using the context below.
If the answer is not present, say:
Information not found in documents.

Context:
{context}

Question:
{query}
"""

    response = client.chat.completions.create(
        model="mistralai/mistral-7b-instruct",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    return response.choices[0].message.content.strip()
