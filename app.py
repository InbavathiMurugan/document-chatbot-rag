import streamlit as st

from src.document_loader import load_documents
from src.text_chunker import create_chunks
from src.embeddings import load_embedding_model
from src.vector_database import create_vector_db
from src.rag_pipeline import get_answer

st.set_page_config(
    page_title="Enterprise Document Chatbot",
    layout="wide"
)

st.title("📄 Enterprise Document Chatbot")

pdf_file = st.file_uploader(
    "Upload PDF",
    type="pdf"
)

if pdf_file:

    with open(
        f"uploads/uploaded_pdfs/{pdf_file.name}",
        "wb"
    ) as f:
        f.write(pdf_file.getbuffer())

    documents = load_documents(
        f"uploads/uploaded_pdfs/{pdf_file.name}"
    )

    chunks = create_chunks(documents)

    embedding_model = load_embedding_model()

    vector_db = create_vector_db(
        chunks,
        embedding_model
    )

    st.success("Document processed successfully.")

    question = st.text_input(
        "Ask your question"
    )

    if question:

        answer = get_answer(
            vector_db,
            question
        )

        st.write("### Answer")
        st.write(answer)