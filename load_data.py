import pandas as pd

from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

# -------------------------
# Load Dataset
# -------------------------
df = pd.read_csv("hospital_cleaned.csv")

# -------------------------
# Convert rows to Documents
# -------------------------
documents = []

for _, row in df.iterrows():
    doc = Document(
        page_content=row["Feedback"],
        metadata={
            "rating": int(row["Ratings"]),
            "sentiment": int(row["Sentiment Label"])
        }
    )
    documents.append(doc)

print(f"Loaded {len(documents)} documents.")

# -------------------------
# Load Embedding Model
# -------------------------
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# -------------------------
# Create Chroma Vector Store
# -------------------------
vector_store = Chroma.from_documents(
    documents=documents,
    embedding=embeddings,
    persist_directory="chroma_db"
)

print("✅ Vector database created successfully!")