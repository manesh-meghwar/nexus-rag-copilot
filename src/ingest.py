import os
os.environ["HF_HUB_DISABLE_SSL_VERIFICATION"] = "1"
from dotenv import load_dotenv
from langchain_community.document_loaders import PyMuPDFLoader, CSVLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

load_dotenv()

def create_vector_db():
    print("Starting data ingestion...")
    all_documents = []

    # 1. Load PDF
    pdf_path = "./data/Nexus Tech HR Handbook.pdf"
    if os.path.exists(pdf_path):
        pdf_loader = PyMuPDFLoader(pdf_path)
        all_documents.extend(pdf_loader.load())
        print("PDF loaded.")

    # 2. Load CSV
    csv_path = "./data/nexus_tech_company_holidays.csv"
    if os.path.exists(csv_path):
        csv_loader = CSVLoader(csv_path)
        all_documents.extend(csv_loader.load())
        print("CSV loaded.")

    # 3. Split text
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = text_splitter.split_documents(all_documents)

    # 4. Use the LOCAL HuggingFace model (No API key, no downloads from Groq)
    print("Loading local embedding model (this will download ~80MB on the first run)...")
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={'device': 'cpu'},
        encode_kwargs={'normalize_embeddings': False}
    )
    
    print("Embedding and saving to ChromaDB...")
    Chroma.from_documents(chunks, embeddings, persist_directory="./chroma_db")
    print(f"Success! Ingested {len(chunks)} chunks into the Vector Database.")

if __name__ == "__main__":
    create_vector_db()