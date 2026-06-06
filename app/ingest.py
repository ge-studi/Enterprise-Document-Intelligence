from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
import os

pdf_folder = "data/pdfs"

documents = []

for file in os.listdir(pdf_folder):

    if file.endswith(".pdf"):

        loader = PyPDFLoader(
            os.path.join(pdf_folder, file)
        )

        documents.extend(
            loader.load()
        )

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = splitter.split_documents(
    documents
)

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = Chroma.from_documents(
    chunks,
    embeddings,
    persist_directory="vectorstore"
)

print("Vector database created")