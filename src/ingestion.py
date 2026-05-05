import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

def ingest_pdfs():
    docs = []

    for file in os.listdir("data/policies"):
        loader = PyPDFLoader(f"data/policies/{file}")
        pages = loader.load()

        for p in pages:
            p.metadata["source"] = file

        docs.extend(pages)

    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = splitter.split_documents(docs)

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-mpnet-base-v2"
    )

    db = FAISS.from_documents(chunks, embeddings)
    db.save_local("faiss_index")