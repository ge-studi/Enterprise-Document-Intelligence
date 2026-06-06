from app.retrieval import retrieve

docs = retrieve("Hello")

print("Documents Found:", len(docs))

for i, doc in enumerate(docs):
    print(f"\nDocument {i+1}")
    print(doc.page_content[:200])