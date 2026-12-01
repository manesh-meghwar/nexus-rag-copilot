# 🏢 Nexus Tech HR Copilot (RAG Application)

![App Screenshot](images/image1.png)
![App Screenshot](images/image2.png)
![App Screenshot](images/image3.png)

An enterprise-grade, Retrieval-Augmented Generation (RAG) application that allows employees to query an HR Handbook (PDF) and Company Holidays (CSV) using natural language. 

Built with **Groq (Llama 3)** for ultra-fast inference, **LangChain** for orchestration, **ChromaDB** for vector storage, and **Streamlit** for the frontend.

## 🚀 Live Demo
🔗 **[Insert your Render/HuggingFace Link Here]**

---

## 🧠 Architecture

1. **Ingestion:** Loads a PDF (HR Handbook) and CSV (Holidays) using LangChain Document Loaders.
2. **Chunking & Embedding:** Splits text into manageable chunks and embeds them locally using HuggingFace's `BAAI/bge-small-en-v1.5`.
3. **Vector Database:** Stores the embeddings in ChromaDB.
4. **Retrieval & Generation:** When a user asks a question, the system retrieves the most relevant chunks and passes them to the **Groq API (Llama 3)** to generate a strictly context-based answer (preventing hallucinations).

---

## 🛠️ Tech Stack
*   **LLM:** [Groq API](https://console.groq.com/) (Llama 3 8B)
*   **Framework:** LangChain
*   **Vector Database:** ChromaDB
*   **Embeddings:** HuggingFace (`BAAI/bge-small-en-v1.5`)
*   **Frontend:** Streamlit
*   **DevOps:** Docker, GitHub Actions (CI/CD)
*   **Deployment:** Render (or Hugging Face Spaces)

---

## ⚙️ How to Setup and Run Locally

### Prerequisites
*   Python 3.9+ installed
*   A free [Groq API Key](https://console.groq.com/)



## 🧪 Testing the Application (For Reviewers)

To verify the RAG system is working correctly and not hallucinating, ask the chatbot the following questions:

### 📄 Testing PDF Retrieval (HR Handbook)

**Question:** *"I have been working at Nexus Tech for 4 years. How many PTO days do I get?"*
*   **Expected Answer:** 25 days (200 hours) of PTO per year, accruing at 8.33 hours per pay period.

**Question:** *"Can I carry over my unused PTO to next year, and what is the maximum?"*
*   **Expected Answer:** Yes, up to 5 days (40 hours). Any balance above this is forfeited on December 31.

**Question:** *"If I lose my company laptop, who do I need to contact and how fast?"*
*   **Expected Answer:** Report it to security@nexustech.example within one hour.

### 📅 Testing CSV Retrieval (Holidays)

**Question:** *"When is Juneteenth observed in 2027, and why is the date different?"*
*   **Expected Answer:** It is observed on Friday, June 18, 2027, because the actual holiday (June 19) falls on a Saturday, and company policy observes Saturday holidays on the preceding Friday.

### 🚫 Testing Hallucination Guardrails

**Question:** *"What is the policy for bringing pets to the office?"*
*   **Expected Answer:** *"I am sorry, but that information is not in the handbook."* (Proves the AI is strictly bound to the provided context).