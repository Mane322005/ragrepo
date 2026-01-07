import os
import pickle
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

DATA_DIR = "data"
VECTOR_DIR = "vector_store"
CHUNK_SIZE = 500

os.makedirs(VECTOR_DIR, exist_ok=True)

model = SentenceTransformer("all-MiniLM-L6-v2")

chunks = []

for filename in os.listdir(DATA_DIR):
    path = os.path.join(DATA_DIR, filename)
    with open(path, "r", encoding="utf-8") as f:
        text = f.read().strip()
        if not text:
            continue
        for i in range(0, len(text), CHUNK_SIZE):
            chunks.append(text[i:i + CHUNK_SIZE])

if len(chunks) == 0:
    raise ValueError("No document content found. Please add text to data/*.txt files.")

embeddings = model.encode(chunks)

dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(embeddings))

faiss.write_index(index, f"{VECTOR_DIR}/index.faiss")

with open(f"{VECTOR_DIR}/chunks.pkl", "wb") as f:
    pickle.dump(chunks, f)

print("Documents processed and indexed successfully.")
