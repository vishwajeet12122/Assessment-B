from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_core.documents import Document


def build_vector_store():
    docs = [
        Document(page_content="Apple stock rose 3% after earnings beat."),
        Document(page_content="Tesla announced new AI chips."),
        Document(page_content="Federal Reserve signals possible rate cuts."),
        Document(page_content="Nvidia expands data center operations.")
    ]

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vectorstore = FAISS.from_documents(docs, embeddings)
    return vectorstore