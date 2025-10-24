from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document
import os, time


DOC_DB_DIR = "vectorDB_docs"
MEM_DB_DIR = "vectorDB_mem"

embedding_model = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

def _ensure_dir(path: str):
    if not os.path.exists(path):
        os.makedirs(path, exist_ok=True)


def save_doc_store(chunks):
    """Create or overwrite the document vector store from PDF chunks."""
    _ensure_dir(DOC_DB_DIR)
    db = FAISS.from_documents(documents=chunks, embedding=embedding_model)
    db.save_local(DOC_DB_DIR)
    print("Saved DOC vectorDB.\n")


def load_doc_store():
    if not os.path.exists(DOC_DB_DIR):
        raise FileNotFoundError("DOC store not found. Run embedding step first.")
    return FAISS.load_local(DOC_DB_DIR, embedding_model, allow_dangerous_deserialization=True)


def search_docs(query: str, k: int = 4):
    db = load_doc_store()
    return db.similarity_search(query, k=k)


def _create_or_load_mem_db():
    _ensure_dir(MEM_DB_DIR)
    try:
        return FAISS.load_local(MEM_DB_DIR, embedding_model, allow_dangerous_deserialization=True)
    except Exception:
        seed = [Document(page_content="[seed]", metadata={"type": "seed"})]
        db = FAISS.from_documents(seed, embedding=embedding_model)
        db.save_local(MEM_DB_DIR)
        return db


def add_memory_turn(user_text: str, ai_text: str):
    db = _create_or_load_mem_db()
    ts = int(time.time())
    docs = [
        Document(page_content=user_text, metadata={"role": "user", "ts": ts}),
        Document(page_content=ai_text, metadata={"role": "ai", "ts": ts}),
    ]
    db.add_documents(docs)
    db.save_local(MEM_DB_DIR)


def search_memory(query: str, k: int = 4):
    db = _create_or_load_mem_db()
    return db.similarity_search(query, k=k)


def search_all_context(query: str, k_doc: int = 4, k_mem: int = 4) -> str:
    doc_hits = search_docs(query, k=k_doc) if os.path.exists(DOC_DB_DIR) else []
    mem_hits = search_memory(query, k=k_mem)


    parts = []
    if doc_hits:
        parts.append("## From PDF\n" + "\n\n".join(d.page_content for d in doc_hits))
    if mem_hits:
        parts.append("## From Memory\n" + "\n\n".join(d.page_content for d in mem_hits))
    return "\n\n".join(parts).strip()