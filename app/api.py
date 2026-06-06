from fastapi import FastAPI
from app.retrieval import retrieve
from app.llm import generate_answer
import traceback

app = FastAPI()

@app.get("/")
def home():
    return {"status": "API Running"}

@app.get("/chat")
def chat(query: str):
    try:
        docs = retrieve(query)

        answer = generate_answer(
            query,
            docs
        )

        return {
            "answer": answer
        }

    except Exception:
        return {
            "error": traceback.format_exc()
        }