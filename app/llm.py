from langchain_ollama import OllamaLLM

llm = OllamaLLM(
    model="llama3",
    base_url="http://localhost:11434"
)

def generate_answer(query, docs):
    context = "\n".join([d.page_content for d in docs])

    prompt = f"""
    Use the context below to answer.

    Context:
    {context}

    Question:
    {query}
    """

    return llm.invoke(prompt)