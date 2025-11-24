
from langchain.embeddings import HuggingFaceEmbeddings

# Initialize HuggingFace embeddings (free, no API key needed)
embeddings = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2"  # small and fast embeddings model
)
