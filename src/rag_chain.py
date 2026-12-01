from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

def get_rag_response(user_query):
    # 1. Use the same LOCAL HuggingFace model
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={'device': 'cpu'},
        encode_kwargs={'normalize_embeddings': False}
    )
    
    # 2. Load the Vector DB
    vector_db = Chroma(persist_directory="./chroma_db", embedding_function=embeddings)
    retriever = vector_db.as_retriever(search_kwargs={"k": 10})

    # 3. Initialize Groq LLM (Using your requested model)
    llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)

    # 4. System Prompt
    prompt = ChatPromptTemplate.from_template("""
    You are a professional HR assistant for Nexus Tech. 
    Answer the user's question using ONLY the provided context. 
    If you don't know the answer, say "I am sorry, but that information is not in the handbook."
    Do not make up information.

    IMPORTANT FORMATTING RULES:
    1. DO NOT use HTML tags like <br> or <b>.
    2. DO NOT use LaTeX math formatting like \\( \\) or $.
    3. Use standard Markdown for bullet points and tables.

    Context:
    {context}

    Question: {input}
    """)

    # 5. Build the Chain
    combine_docs_chain = create_stuff_documents_chain(llm, prompt)
    rag_chain = create_retrieval_chain(retriever, combine_docs_chain)

    # 6. Invoke
    response = rag_chain.invoke({"input": user_query})
    return response["answer"]

