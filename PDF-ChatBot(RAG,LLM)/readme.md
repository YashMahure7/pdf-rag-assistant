# 📄 AI PDF Chatbot (RAG) using LangChain, FAISS & Ollama

An intelligent PDF Question-Answering application that allows users to upload PDF documents and interact with them using natural language. The system leverages Retrieval-Augmented Generation (RAG) to retrieve relevant information from documents and generate accurate, context-aware responses using a Large Language Model.

## 🚀 Features

- 📂 Upload PDF documents
- 📖 Extract and process PDF text
- ✂️ Intelligent text chunking
- 🧠 Embedding generation for semantic search
- 🗄️ FAISS vector database integration
- 🔍 Context-aware document retrieval
- 💬 Natural language question answering
- 🤖 Local LLM support with Ollama (Llama 3)
- 🎨 Interactive Streamlit web interface

---

## 🏗️ Architecture

```text
PDF Upload
    ↓
Text Extraction
    ↓
Text Chunking
    ↓
Embeddings Generation
    ↓
FAISS Vector Store
    ↓
Retriever
    ↓
LLM (Ollama/Llama3)
    ↓
Answer Generation
```

---

## 🛠️ Tech Stack

| Category | Technology |
|-----------|------------|
| Frontend | Streamlit |
| Framework | LangChain |
| Vector Database | FAISS |
| LLM | Ollama (Llama 3) |
| PDF Processing | PyPDF2 |
| Language | Python |

---

## 📁 Project Structure

```text
pdf-chatbot/
│
├── app.py
├── requirements.txt
│
├── utils/
│   ├── pdf_loader.py
│   ├── text_splitter.py
│   ├── embeddings.py
│   ├── vector_store.py
│   └── qa_chain.py
│
├── vectorstore/
└── data/
```

---

## ⚡ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/pdf-chatbot-rag.git
cd pdf-chatbot-rag
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Install and Run Ollama

```bash
ollama pull llama3
ollama serve
```

### Launch Application

```bash
streamlit run app.py
```

---

## 🎯 How It Works

1. User uploads a PDF document.
2. PDF text is extracted and divided into chunks.
3. Chunks are converted into vector embeddings.
4. Embeddings are stored in FAISS.
5. User asks a question.
6. Retriever finds the most relevant chunks.
7. LLM generates an answer using retrieved context.
8. Response is displayed in the Streamlit interface.

---

## 📚 Key Concepts Demonstrated

- Retrieval-Augmented Generation (RAG)
- Semantic Search
- Vector Databases
- Embeddings
- Large Language Models (LLMs)
- LangChain Pipelines
- Information Retrieval
- Generative AI Applications

---

## 🔮 Future Enhancements

- Multi-PDF support
- Conversational memory
- Source citations
- OCR for scanned PDFs
- Hybrid search
- Voice-based interaction

---

## 👨‍💻 Author

**Yash Mahure**

Passionate about Data Science, Machine Learning, Generative AI, and building real-world AI applications.

⭐ If you found this project useful, consider giving it a star!