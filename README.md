
# 📚 RAG Document Question Answering System

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-000000?style=flat)
![ChromaDB](https://img.shields.io/badge/ChromaDB-FF6F61?style=flat)
![AI](https://img.shields.io/badge/AI-RAG-blue)

## 🚀 Project Overview

A Retrieval-Augmented Generation (RAG) application that allows users to upload text documents and ask questions about their contents.

The system retrieves relevant document chunks using vector similarity search and generates context-based answers using a locally running Large Language Model (LLM).

## 🎯 Problem Statement

Traditional LLMs may generate inaccurate answers or lack access to specific document information.

This project addresses these limitations by retrieving relevant information from uploaded documents before generating an answer.

## ✨ Key Features

- TXT document upload
- Automatic text extraction
- Text chunking with overlap
- Vector embedding generation
- Persistent ChromaDB storage
- Top-3 relevant chunk retrieval
- Context-based answer generation
- Interactive Streamlit interface
- Local LLM integration using Ollama

## 🛠️ Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Core programming |
| Streamlit | Web interface |
| ChromaDB | Vector database |
| Ollama | Local model execution |
| Nomic Embed Text | Text embeddings |
| Llama 3.2:1B | Answer generation |

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Upload TXT Document] --> B[Text Extraction]
    B --> C[Text Chunking]
    C --> D[Embedding Generation]
    D --> E[(ChromaDB)]
    F[User Question] --> G[Query Embedding]
    G --> H[Similarity Search]
    E --> H
    H --> I[Top 3 Relevant Chunks]
    I --> J[Ollama Llama 3.2]
    F --> J
    J --> K[Final Answer]
```

## ⚙️ How It Works

1. User uploads a text document.
2. The system extracts and splits the text into chunks.
3. Ollama generates vector embeddings.
4. ChromaDB stores the embeddings and text.
5. User enters a question.
6. The system retrieves the three most relevant chunks.
7. Llama generates an answer using the retrieved context.

## 📂 Project Structure

```text
rag-project/
├── app.py
├── rag.py
├── requirements.txt
├── README.md
└── chroma_db/
```

## 💻 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Arun-0807/rag-project.git
cd rag-project
```

### 2. Create Virtual Environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 4. Install Ollama Models

```powershell
ollama pull nomic-embed-text
ollama pull llama3.2:1b
```

Ensure the Ollama server is running.

### 5. Run the Application

```powershell
streamlit run app.py
```

Open http://localhost:8501

## 📖 Usage

1. Upload a TXT document.
2. Click Process Document.
3. Enter your question.
4. Click Ask Question.
5. View the generated answer and retrieved chunks.

## 📊 Configuration

- Chunk size: 500
- Chunk overlap: 50
- Retrieved chunks: 3
- Embedding model: nomic-embed-text
- Generation model: llama3.2:1b

## 🔮 Future Improvements

- PDF and DOCX document support
- Multiple document uploads
- Improved chatbot interface
- Conversation history
- Retrieval evaluation
- Cloud deployment

## 👨‍💻 Author

**Arun A**

CSE Undergraduate | Aspiring Software Engineer

- [GitHub](https://github.com/Arun-0807)
- [LinkedIn](https://www.linkedin.com/in/arun-a-50315b353/)

---

⭐ If you find this project useful, consider giving it a star!
