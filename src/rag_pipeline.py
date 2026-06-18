from langchain_google_genai import ChatGoogleGenerativeAI
from src.config import GOOGLE_API_KEY
from src.retriever import retrieve_documents
from src.prompt_template import generate_prompt


def get_answer(vector_db, question):

    documents = retrieve_documents(
        vector_db,
        question
    )

    context = "\n".join(
        [doc.page_content for doc in documents]
    )

    prompt = generate_prompt(
        context,
        question
    )

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=GOOGLE_API_KEY
    )

    response = llm.invoke(prompt)

    return response.content