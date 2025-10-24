from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

template = """
Answer the question below.

Here is the conversation history: {context}
`
Question: {question}

Answer:
"""

llm = OllamaLLM(model="llama3.2:3b") # Can change model here
prompt = ChatPromptTemplate.from_template(template)
chain = prompt | llm

def get_chain():
    print("Create model successfully.\n")
    return chain
    




