from dotenv import load_dotenv

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

# ----------------------------
# Load Embedding Model
# ----------------------------
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# ----------------------------
# Load Chroma DB
# ----------------------------
vector_store = Chroma(
    persist_directory="chroma_db",
    embedding_function=embeddings
)

# ----------------------------
# Create Retriever
# ----------------------------
retriever = vector_store.as_retriever(
    search_kwargs={"k": 5}
)

# ----------------------------
# Load Gemini
# ----------------------------
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)


def get_answer(question):
    # Retrieve relevant feedback
    docs = retriever.invoke(question)

    context = "\n\n".join([doc.page_content for doc in docs])

    prompt = f"""
You are a healthcare feedback analyst.

Use ONLY the patient feedback provided below to answer the question.
If the answer cannot be found in the feedback, say:
"I couldn't find enough information in the patient feedback."

Patient Feedback:
{context}

Question:
{question}

Answer:
"""

    response = llm.invoke(prompt)

    return response.content