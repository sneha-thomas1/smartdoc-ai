# 🧠 SmartDoc AI — AI-Powered Document Intelligence System

SmartDoc AI is an AI-powered document question-answering system that allows users to upload documents (PDF, DOCX, TXT) and ask natural language questions over them. It uses a Retrieval-Augmented Generation (RAG) architecture with hybrid search (BM25 + vector similarity search) and LLM-based reasoning to deliver accurate, context-aware answers.

Built using FastAPI + Python + LangChain + FAISS.

---

# 🚀 Features

- 📄 Upload and process documents (PDF, DOCX, TXT)
- ✂️ Intelligent text chunking with overlap
- 🔍 Hybrid retrieval (BM25 + Vector Search)
- 🧠 RAG pipeline for grounded answers
- 🤖 LLM responses via LangChain
- ⚡ FastAPI backend
- 🧩 Modular architecture

---

# 🏗️ Architecture

User Query → Hybrid Retrieval → Context Builder → LLM → Answer

---

# 🛠️ Tech Stack

- Python
- FastAPI
- LangChain
- FAISS
- BM25
- OpenAI / LLMs

---

# 📁 Project Structure

backend/
  app/
  ingestion/
  retrieval/
  chains/
  api/
frontend/
README.md

---

# ⚙️ Setup

```bash
git clone https://github.com/your-username/smartdoc-ai.git
cd smartdoc-ai
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

# ▶️ Run

```bash
cd backend
PYTHONPATH=. uvicorn app.main:app --reload
```

---

# 📌 Example

Upload document → Ask question → Get AI answer

---

# 👨‍💻 Author

AI Engineering project demonstrating RAG systems using LangChain.
