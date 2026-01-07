import streamlit as st
from rag import retrieve_chunks, generate_answer


st.set_page_config(page_title="Construction RAG Assistant")

st.title("🏗️ Construction Marketplace AI Assistant")

query = st.text_input("Ask a question")

if query:
    chunks = retrieve_chunks(query)
    context = "\n\n".join(chunks)
    answer = generate_answer(query, context)

    st.subheader("🔍 Retrieved Context")
    for i, c in enumerate(chunks, 1):
        st.write(f"Chunk {i}:")
        st.write(c)

    st.subheader("Final Answer")
    st.write(answer)
