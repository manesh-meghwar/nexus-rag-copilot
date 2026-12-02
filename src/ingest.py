import os
import glob
from dotenv import load_dotenv
from langchain_community.document_loaders import PyMuPDFLoader, CSVLoader, UnstructuredPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

load_dotenv()

def create_vector_db():
    print("Starting data ingestion...")
    all_documents = []

    # 1. Load ALL PDFs in the data folder
    pdf_files = glob.glob("./data/*.pdf") 
    if pdf_files:
        for pdf_path in pdf_files:
            file_name = os.path.basename(pdf_path)
            print(f"Loading: {file_name}")
            
            # --- NEW LOGIC: Different loaders for different PDFs ---
            if "resume" in file_name.lower():
                # Use Unstructured with OCR for the Canva Resume
                print("  -> Detected Resume. Using OCR (Unstructured)...")
                try:
                    pdf_loader = UnstructuredPDFLoader(pdf_path, strategy="hi_res")
                    pdf_docs = pdf_loader.load()
                except Exception as e:
                    print(f"  -> OCR failed ({e}). Falling back to PyMuPDF...")
                    pdf_loader = PyMuPDFLoader(pdf_path)
                    pdf_docs = pdf_loader.load()
            else:
                # Use PyMuPDF for clean PDFs like the HR Handbook
                pdf_loader = PyMuPDFLoader(pdf_path)
                pdf_docs = pdf_loader.load()
            # -------------------------------------------------------

            # Add metadata so we know which file it came from
            for doc in pdf_docs:
                doc.metadata["source_name"] = file_name 
                
            all_documents.extend(pdf_docs)
        print(f"Loaded {len(pdf_files)} PDF files.")

    # 2. Load ALL CSVs in the data folder
    csv_files = glob.glob("./data/*.csv")
    if csv_files:
        for csv_path in csv_files:
            file_name = os.path.basename(csv_path)
            print(f"Loading: {file_name}")
            csv_loader = CSVLoader(csv_path)
            csv_docs = csv_loader.load()
            
            for doc in csv_docs:
                doc.metadata["source_name"] = file_name
                
            all_documents.extend(csv_docs)
        print(f"Loaded {len(csv_files)} CSV files.")

    # 3. Split text
    print("Splitting text into chunks...")
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = text_splitter.split_documents(all_documents)

    # 4. Load Local Embeddings
    print("Loading local embedding model...")
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={'device': 'cpu'},
        encode_kwargs={'normalize_embeddings': False}
    )
    
    # 5. Save to ChromaDB
    print("Embedding and saving to ChromaDB...")
    Chroma.from_documents(chunks, embeddings, persist_directory="./chroma_db")
    print(f"Success! Ingested {len(chunks)} chunks from all files into the Vector Database.")

if __name__ == "__main__":
    create_vector_db()