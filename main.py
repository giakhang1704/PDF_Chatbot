from chatbot.model import get_chain
from loaders.pdf_loader import extract_text
from embedding.vector_store import save_doc_store, search_all_context, add_memory_turn


CONVO_FILE = "conversation.txt" 

def save_conversation(user: str, response: str):
    try:
        with open(CONVO_FILE, "a", encoding="utf-8") as f:
            f.write(f"User: {user}\nAI: {response}\n\n")
    except Exception:
        pass


def chat():
    chain = get_chain()


    pdf_path = input("Enter path to your PDF file: ").strip()
    chunks = extract_text(pdf_path)
    save_doc_store(chunks)


    print("PDF Chatbot! Type 'exit' to quit.")
    while True:
        user_input = input("Question: ")
        if user_input.lower() == "exit":
            break

        context = search_all_context(user_input, k_doc=4, k_mem=4)
        response = chain.invoke({"context": context, "question": user_input})
        print("Answer:", response, "\n")


    add_memory_turn(user_input, str(response))
    save_conversation(user_input, str(response))


if __name__ == "__main__":
    chat()