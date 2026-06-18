def generate_prompt(context, question):

    prompt = f"""
You are an AI assistant.

Answer only using the provided context.

Context:
{context}

Question:
{question}

If the answer is not found in the context,
say:
"I couldn't find the answer in the uploaded documents."
"""

    return prompt