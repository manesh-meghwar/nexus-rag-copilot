from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain.chains import create_retrieval_chain, create_history_aware_retriever
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

load_dotenv()

def get_rag_response(user_query, chat_history=[]):
    # 1. Use the same LOCAL HuggingFace model
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={'device': 'cpu'},
        encode_kwargs={'normalize_embeddings': False}
    )
    
    # 2. Load the Vector DB
    vector_db = Chroma(persist_directory="./chroma_db", embedding_function=embeddings)
    retriever = vector_db.as_retriever(search_kwargs={"k": 10})

    # 3. Initialize Groq LLM
    llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)

    # 4. Contextualize Question Prompt (Memory / Query Rewriting)
    contextualize_q_system_prompt = """Given a chat history and the latest user question 
    which might reference context in the chat history, formulate a standalone question 
    which can be understood without the chat history. Do NOT answer the question, 
    just reformulate it if needed and otherwise return it as is."""
    
    contextualize_q_prompt = ChatPromptTemplate.from_messages([
        ("system", contextualize_q_system_prompt),
        MessagesPlaceholder("chat_history"),
        ("human", "{input}"),
    ])
    
    history_aware_retriever = create_history_aware_retriever(
        llm, retriever, contextualize_q_prompt
    )

    # 5. System Prompt (Updated for Multi-Document Support)
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are a professional AI assistant with access to multiple documents, including the Nexus Tech HR Handbook, Company Holidays CSV, and Manesh's Resume. 
        
        Answer the user's question using ONLY the provided context. 
        If you don't know the answer, say "I am sorry, but that information is not in the provided documents."
        Do not make up information.

        IMPORTANT FORMATTING RULES:
        1. DO NOT use HTML tags like <br> or <b>.
        2. DO NOT use LaTeX math formatting like \\( \\) or $.
        3. Use standard Markdown for bullet points and tables.

        Context:
        {context}
        """),
        MessagesPlaceholder("chat_history"),
        ("human", "{input}"),
    ])

    # 6. Build the Chain
    combine_docs_chain = create_stuff_documents_chain(llm, prompt)
    rag_chain = create_retrieval_chain(history_aware_retriever, combine_docs_chain)

    # 7. Invoke
    response = rag_chain.invoke({
        "input": user_query,
        "chat_history": chat_history
    })
    return response["answer"]