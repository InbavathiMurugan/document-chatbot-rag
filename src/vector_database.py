from langchain_community.vectorstores import FAISS


def create_vector_db(chunks, embedding_model):

    vector_db = FAISS.from_documents(
        chunks,
        embedding_model
    )

    vector_db.save_local("vector_store/faiss_index")

    return vector_db