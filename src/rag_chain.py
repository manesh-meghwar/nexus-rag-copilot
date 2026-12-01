from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate

def get_rag_response(user_query):
    # 1. Load the Vector DB
    embeddings = HuggingFaceEmbeddings(model_name="BAAI/bge-small-en-v1.5")
    vector_db = Chroma(persist_directory="./chroma_db", embedding_function=embeddings)
    
    # Retrieve top 3 most relevant chunks
    retriever = vector_db.as_retriever(search_kwargs={"k": 3})

    # 2. Initialize Groq LLM (Ensure GROQ_API_KEY is in your environment)
    # Using Llama 3 8B for fast, accurate responses
    llm = ChatGroq(model="llama3-8b-8192", temperature=0)

    # 3. System Prompt (Strictly bound to context to prevent hallucination)
    prompt = ChatPromptTemplate.from_template("""
    You are a professional HR assistant for Nexus Tech. 
    Answer the user's question using ONLY the provided context. 
    If you don't know the answer, say "I am sorry, but that information is not in the handbook."
    Do not make up information.

    Context:
    {context}

    Question: {input}
    """)

    # 4. Build the Chain
    combine_docs_chain = create_stuff_documents_chain(llm, prompt)
    rag_chain = create_retrieval_chain(retriever, combine_docs_chain)

    # 5. Invoke
    response = rag_chain.invoke({"input": user_query})
    return response["answer"]