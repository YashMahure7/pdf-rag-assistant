import streamlit as st
import os
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from utils.pdf_loader import extract_text
from utils.text_splitter import split_text
from utils.vector_store import create_vector_store
from utils.qa_chain import load_llm, create_retriever, create_qa_chain

st.set_page_config(page_title="PDF Chatbot", layout="centered")
st.title("📚 PDF Chatbot")

# Configurations
DB_PATH = "vectorstore/faiss_index"
os.makedirs("data", exist_ok=True)
embeddings = OllamaEmbeddings(model="nomic-embed-text")

uploaded_file = st.file_uploader("Upload your PDF document to start chatting:", type="pdf")

if uploaded_file:
    file_path = f"data/{uploaded_file.name}"
    
    # Process PDF and build Vector Store only if it doesn't exist yet
    if not os.path.exists(file_path) or not os.path.exists(DB_PATH):
        with st.spinner("Processing PDF and creating knowledge base..."):
            with open(file_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
            
            # Ingestion pipeline
            raw_text = extract_text(file_path)
            text_chunks = split_text(raw_text)
            create_vector_store(text_chunks, embeddings)
            st.success("Document analyzed successfully!")

    # Chat Interface Setup
    try:
        vectorstore = FAISS.load_local(DB_PATH, embeddings, allow_dangerous_deserialization=True)
        qa_chain = create_qa_chain(load_llm(), create_retriever(vectorstore))

        st.write("---")
        query = st.text_input("Ask a question about your uploaded document:")
        
        if query:
            with st.spinner("Llama3 is thinking..."):
                response = qa_chain.invoke({"input": query})
                st.subheader("Answer:")
                st.write(response["answer"])
                
    except Exception as e:
        st.error(f"Initialization Error: {e}")
else:
    st.info("Please upload a PDF file above to activate the Chatbot interface.")