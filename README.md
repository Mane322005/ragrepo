# 🏗️ Mini RAG – Construction Marketplace AI Assistant

This project is a small AI assistant built for a construction marketplace.  
It answers user questions **only using internal documents** such as policies, FAQs, or specifications, instead of relying on general AI knowledge.

The goal is to show how a **Retrieval-Augmented Generation (RAG)** system works in a clear and practical way.

---

## What does this project do?

- Reads internal construction-related documents
- Finds the most relevant information for a user’s question
- Uses an AI model to generate an answer **only from that information**
- Shows both:
  - the retrieved document content
  - the final answer

This makes the system **transparent, trustworthy, and explainable**.

---

## How it works (simple explanation)

1. Internal documents are stored as text files.
2. Each document is broken into small pieces (chunks).
3. Each chunk is converted into a numerical embedding.
4. All embeddings are stored locally using FAISS.
5. When a user asks a question:
   - the system finds the most relevant chunks
   - those chunks are given to the AI model
   - the AI answers using only that content

If the answer is not in the documents, the assistant clearly says so.

---

## Tools and technologies used

- **Python** – main programming language  
- **Sentence Transformers** – to create embeddings  
- **FAISS** – for fast semantic search  
- **Mistral 7B (via OpenRouter)** – to generate answers  
- **Streamlit** – to build the chatbot interface  

All data stays local except the LLM call.

---

## Project structure
mini-rag/
├── app.py # Chatbot user interface
├── ingest.py # Document processing and indexing
├── rag.py # Retrieval and answer generation logic
├── requirements.txt
├── README.md
│
├── data/ # Internal documents
│ ├── doc1.txt
│ ├── doc2.txt
│ └── doc3.txt
│
└── vector_store/ # Generated automatically
├── index.faiss
└── chunks.pk


---

## How documents are handled

- Documents are stored in the `data/` folder.
- They are split into small chunks so the system can search accurately.
- Empty documents are ignored to avoid errors.

---

## How answers are generated safely

The AI model is instructed to:
- answer **only from the retrieved document content**
- say **“Information not found in documents.”** if the answer is missing

This prevents hallucinations and unsupported answers.

---

## How to run this project locally

### 1. Install dependencies
```bash
python -m pip install -r requirements.txt
python ingest.py
setx OPENROUTER_API_KEY "sk-or-xxxxxxxxxxxx"
python -m streamlit run app.py
http://localhost:8501
Example questions you can ask

What factors affect construction project delays?

What causes payment delays in construction projects?

What safety policies are required on construction sites?

How do regulatory approvals impact project timelines?

Test for hallucination control

What is the salary of construction engineers?

Correct response:Information not found in documents.






