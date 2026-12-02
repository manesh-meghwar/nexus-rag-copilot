# from langchain_community.vectorstores import Chroma
# from langchain_community.embeddings import HuggingFaceEmbeddings

# # 1. Load the same embedding model you used for ingestion
# embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# # 2. Connect to the local database
# db = Chroma(persist_directory="./chroma_db", embedding_function=embeddings)

# # 3. Get all the data (the text chunks and their metadata)
# data = db.get()

# # 4. Print the first 5 chunks to see what the AI "sees"
# print(f"Total chunks in database: {len(data['documents'])}\n")

# for i in range(min(5, len(data['documents']))):
#     print(f"--- Chunk {i+1} ---")
#     print(f"Source: {data['metadatas'][i]}")
#     print(f"Text: {data['documents'][i][:300]}...") # Print first 300 characters
#     print("\n")










# ----------------------------------------------------------------------------------



from langchain_community.embeddings import HuggingFaceEmbeddings

# 1. Load the model
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# 2. Embed a sentence
text = "I want to take a vacation."
vector = embeddings.embed_query(text)

# 3. Print it!
print(f"The sentence was turned into {len(vector)} numbers.\n")
print(f"Here are the first 10 numbers (the vector):\n {vector[:10]}")

# 4. Prove that similar sentences have similar numbers!
text2 = "How many PTO days do I get?"
vector2 = embeddings.embed_query(text2)

print(f"\nSentence 2 first 10 numbers:\n {vector2[:10]}")