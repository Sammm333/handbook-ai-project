from llm.grok_client import call_llm

def answer_question(context, question):
    messages = [
        {"role": "system", "content": "Answer using the provided context only."},
        {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"}
    ]
    return call_llm(messages)
