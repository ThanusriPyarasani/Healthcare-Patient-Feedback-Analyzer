# 🏥 Healthcare Patient Feedback Analyzer using RAG

An AI-powered healthcare feedback analysis system built using **Retrieval-Augmented Generation (RAG)**. The application allows users to ask natural language questions about patient feedback and receive context-aware answers generated using **Google Gemini** and **LangChain**.

## 🚀 Features

- 🔍 Semantic search over patient feedback using embeddings
- 🤖 AI-powered question answering with Google Gemini
- 📚 Retrieval-Augmented Generation (RAG)
- 🧠 Vector database using ChromaDB
- 💬 Interactive Streamlit web interface
- 📊 Analysis of patient reviews and sentiment-related insights

## 🛠️ Tech Stack

- Python
- LangChain
- Google Gemini API
- ChromaDB
- HuggingFace Embeddings (`all-MiniLM-L6-v2`)
- Streamlit
- Pandas

## 📂 Project Structure

```
Healthcare_Patient_Feedback_Analyzer/
│
├── app.py                 # Streamlit UI
├── load_data.py           # Loads and embeds dataset
├── rag_pipeline.py        # RAG pipeline
├── hospital_cleaned.csv   # Patient feedback dataset
├── chroma_db/             # Chroma vector database
├── requirements.txt
├── .env
└── README.md
```

## ⚙️ How It Works

1. Patient feedback is loaded from the dataset.
2. Each feedback entry is converted into vector embeddings.
3. Embeddings are stored in ChromaDB.
4. When a user asks a question:
   - Relevant feedback is retrieved from the vector database.
   - Retrieved context is sent to Google Gemini.
   - Gemini generates an accurate, context-aware response.

## 💡 Example Questions

- What are the common complaints from patients?
- Summarize the negative feedback.
- Are patients satisfied with the doctors?
- What do patients say about waiting times?
- What improvements should the hospital consider?

## 📸 Demo

*(Add screenshots or GIFs here)*

## ▶️ Installation

Clone the repository:

```bash
git clone <repository-url>
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```text
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
```

Run the application:

```bash
streamlit run app.py
```

## 📈 Future Improvements

- Interactive sentiment dashboard
- Charts for ratings and feedback trends
- Source citation for retrieved feedback
- Advanced filtering by rating or sentiment
- Multi-language patient feedback support

## 🤝 Contributing

Contributions are welcome! Feel free to fork the repository and submit a pull request.

## 📄 License

This project is intended for educational and research purposes.