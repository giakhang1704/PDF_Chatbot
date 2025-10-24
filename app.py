import os, sys, time, shutil
import streamlit as st

ROOT = os.path.dirname(os.path.abspath(__file__))
if ROOT not in sys.path:
    sys.path.append(ROOT)

from chatbot.model import get_chain                     
from loaders.pdf_loader import extract_text
from embedding.vector_store import (
    save_doc_store, search_all_context, add_memory_turn
)

st.set_page_config(page_title="PDF Chatbot ", layout="wide")
st.title("PDF Chatbot")

@st.cache_resource(show_spinner=False)
def load_chain():
    return get_chain()

if "pdf_ready" not in st.session_state:
    st.session_state.pdf_ready = False
if "messages" not in st.session_state:
    st.session_state.messages = []  
if "last_indexed" not in st.session_state:
    st.session_state.last_indexed = None

chain = load_chain()

def reset_all():
    """Remove both vector stores and UI state."""
    for d in ["vectorDB_docs", "vectorDB_mem"]:
        try:
            shutil.rmtree(os.path.join(ROOT, d))
        except FileNotFoundError:
            pass
        except Exception as e:
            st.error(f"Failed to remove {d}: {e}")

    try:
        os.remove(os.path.join(ROOT, "tmp.pdf"))
    except FileNotFoundError:
        pass

    st.session_state.pdf_ready = False
    st.session_state.messages = []
    st.session_state.last_indexed = None


with st.sidebar:
    st.subheader("Upload & Index PDF")
    pdf_file = st.file_uploader("Choose a PDF", type=["pdf"], key="pdf_uploader")

    if st.button("Index / Reindex"):
        if not pdf_file:
            st.warning("Please choose a PDF first.")
        else:
            with open(os.path.join(ROOT, "tmp.pdf"), "wb") as f:
                f.write(pdf_file.read())
            chunks = extract_text(os.path.join(ROOT, "tmp.pdf"))
            save_doc_store(chunks)
            st.session_state.pdf_ready = True
            st.session_state.last_indexed = time.strftime("%Y-%m-%d %H:%M:%S")
            st.success("PDF loaded & indexed.")
            st.caption(f"Last indexed: {st.session_state.last_indexed}")

    st.divider()
    if st.button("Reset All (Docs + Memory)"):
        reset_all()
        st.success("All vector stores and chat history cleared.")

    # status
    if st.session_state.pdf_ready:
        st.success("PDF index ready.")
        if st.session_state.last_indexed:
            st.caption(f"Last indexed: {st.session_state.last_indexed}")
    else:
        st.info("Upload a PDF and click **Index / Reindex** to start.")

st.divider()


for msg in st.session_state.messages:
    with st.chat_message("user" if msg["role"] == "user" else "assistant"):
        st.markdown(msg["content"])


prompt = st.chat_input("Type your question...")
if prompt:
    if not st.session_state.pdf_ready:
        st.warning("Please upload and index a PDF first.")
    else:
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        ctx = search_all_context(prompt, k_doc=4, k_mem=4)
        ans = chain.invoke({"context": ctx, "question": prompt})
        ans_str = str(ans)

        add_memory_turn(prompt, ans_str)
        st.session_state.messages.append({"role": "assistant", "content": ans_str})

        with st.chat_message("assistant"):
            st.markdown(ans_str)
