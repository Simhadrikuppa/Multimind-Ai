from rag.embeddings import get_embedding_model

# Load embedding model
embeddings = get_embedding_model()

# Sample text
text = "Python is used in Machine Learning."

# Convert text into a vector
vector = embeddings.embed_query(text)

print("Embedding generated successfully!")
print("Vector length:", len(vector))
print("First 10 numbers:", vector[:10])