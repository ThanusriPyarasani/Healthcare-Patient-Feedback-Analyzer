import streamlit as st
from rag_pipeline import get_answer

st.set_page_config(
    page_title="Healthcare Feedback RAG",
    page_icon="🏥"
)

st.sidebar.title("🏥 Healthcare RAG")
st.sidebar.write("Built using LangChain + Gemini + Chroma")

st.sidebar.markdown("### 💡 Try asking:")
st.sidebar.write("""
- What are the common complaints?
- Summarize negative feedback.
- Are patients satisfied with the doctors?
- What improvements should the hospital consider?
""")

st.title("🏥 Healthcare Patient Feedback Analyzer")
st.write("Ask questions about patient feedback using RAG.")

question = st.text_input("Enter your question")

if st.button("Get Answer"):
    if question.strip():
        with st.spinner("Analyzing patient feedback..."):
            answer = get_answer(question)

        st.success("Answer")
        st.write(answer)
    else:
        st.warning("Please enter a question.")