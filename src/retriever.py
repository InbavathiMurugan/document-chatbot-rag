def retrieve_documents(vector_db, question):

    documents = vector_db.similarity_search(
        question,
        k=3
    )

    return documents