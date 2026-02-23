import streamlit as st
from rag_backend import rag_chain

st.set_page_config(page_title="RAG Chatbot")

st.title("📄 RAG AI Chatbot")

question = st.text_input("Ask a question from the knowledge base:")

if st.button("Ask"):
    if question:
        with st.spinner("Thinking..."):
            answer = rag_chain(question)
        st.write("### Answer:")
        st.write(answer)