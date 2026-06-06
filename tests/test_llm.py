from app.llm import generate_answer

docs = [
    type(
        "obj",
        (object,),
        {
            "page_content":
            "Employees receive 20 annual leaves."
        }
    )
]

print(
    generate_answer(
        "How many annual leaves?",
        docs
    )
)