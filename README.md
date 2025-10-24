# 📄 PDF Chatbot — Localhost + Vector Memory

An intelligent chatbot that allows users to **interactively query PDF documents** (text-based or scanned) using **local LLM inference (via Ollama)** and **semantic vector search (FAISS)**.  
The system supports **long-term memory** for context-aware conversations, providing human-like continuity across sessions.

---

## Features
- **Context-Aware Chat** – Maintains conversation history via a persistent FAISS memory store.  
- **PDF Understanding** – Handles both text and image-based PDFs (OCR powered by Tesseract + Poppler).  
- **Vector Search (FAISS)** – Retrieves the most semantically relevant chunks for each question.  
- **Modular Architecture** – Clean separation of modules (`model.py`, `pdf_loader.py`, `vector_store.py`).  
- **Dual Interface Options**:
  - Command-line interface (`main.py`)
  - Interactive **web UI** via Streamlit (`app.py`)  
- **Local LLM Integration** – Runs fully offline with **Ollama** and models like `llama3.1:8b`.  
- **Persistent Storage** – Saves embeddings and memory between runs for continuity and efficiency.
---

## Prerequisites

Before running, ensure the following components are installed and configured.

### Environment
- **Python 3.9+**
- Recommended OS: Windows 10+, macOS, or Ubuntu 22.04+

### Ollama (Local LLM)
1. Install Ollama → [https://ollama.ai/download](https://ollama.ai/download)
2. Pull a supported model (recommended `llama3.1:8b` or `llama3.1:2b`):
   ```bash
   ollama pull llama3.1:8b
   ```
3. Verify installation:
   ```bash
   ollama run llama3.1:8b
   ```

### PDF & OCR Dependencies
Install these tools for full PDF and OCR support:
- **Tesseract OCR**
  - Windows: [UB Mannheim Tesseract Installer](https://github.com/UB-Mannheim/tesseract/wiki)
  - macOS: `brew install tesseract`
  - Ubuntu: `sudo apt install tesseract-ocr`
- **Poppler**
  - Windows: [Download Poppler for Windows](https://poppler.freedesktop.org/)
  - macOS: `brew install poppler`
  - Ubuntu: `sudo apt install poppler-utils`

---

## Installation

Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate      # Windows
# or
source .venv/bin/activate   # macOS/Linux
```

Install all dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Chatbot

### CLI Mode
Run the chatbot from your terminal:
```bash
python main.py
```
Steps:
1. Enter the path to your PDF file.  
2. Ask questions in natural language.  
3. Type `exit` to end the session.

---

### Web Interface (Localhost)

#### **Streamlit** 
```bash
streamlit run app.py
```
Access the app at:
[http://localhost:8501](http://localhost:8501)

---

## Memory and Reset Options

| Memory Type | Folder | Description | When to Delete |
|--------------|---------|--------------|----------------|
| **Document Embeddings** | `vectorDB_docs/` | Stores PDF content embeddings | When loading a new PDF |
| **Conversation Memory** | `vectorDB_mem/` | Stores chat history embeddings | When starting a new conversation |

You can also use the **“Reset All (Docs + Memory)”** button in the Streamlit sidebar to clear all data safely.

---

## Project Structure

```
local_pdf_chatbot/
├─ app.py                # Web interface
├─ main.py               # CLI chatbot
├─chatbot/
|    └─ model.py         # LLM setup and prompt template
├─loaders/
|    └─ pdf_loader.py    # PDF reading and OCR utilities
├─embedding/
|    └─ vector_store.py  # FAISS-based vector store and search
└─ requirements.txt
---







