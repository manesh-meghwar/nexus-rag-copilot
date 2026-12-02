# 🏢 Nexus Tech HR Copilot (RAG Application)

![App Screenshot](images/image1.png)
![App Screenshot](images/image2.png)
![App Screenshot](images/image3.png)
![App Screenshot](images/image4.png)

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

To verify the RAG system is working correctly (and not hallucinating), try asking the chatbot the following questions:

### 📝 1. Resume Retrieval (OCR Test)
*   **Q:** "What is Manesh's CGPA at Ocean University of China?"
    *   *Expected:* 3.60/4.00
*   **Q:** "What was his role at Codelabs?"
    *   *Expected:* Software Developer (Web) from April 2020 to November 2021.

### 📄 2. HR Handbook Retrieval (Table & Text Test)
*   **Q:** "I have been working at Nexus Tech for 4 years. How many PTO days do I get?"
    *   *Expected:* 25 days (200 hours) of PTO per year.
*   **Q:** "If I lose my company laptop, who do I need to contact and how fast?"
    *   *Expected:* Report it to security@nexustech.example within one hour.

### 📅 3. Holidays CSV Retrieval (Structured Data Test)
*   **Q:** "When is Juneteenth observed in 2027, and why is the date different?"
    *   *Expected:* Friday, June 18, 2027, because June 19 falls on a Saturday.

### 🧠 4. Conversational Memory Test
*   **Q1:** "How many PTO days do I get after 3 years?"
*   **Q2 (Follow-up):** "What about after 5 years?"
    *   *Expected:* The AI remembers the context and answers 30 days.

### 🚫 5. Hallucination Guardrail Test
*   **Q:** "What is the policy for bringing pets to the office?"
    *   *Expected:* "I am sorry, but that information is not in the provided documents."