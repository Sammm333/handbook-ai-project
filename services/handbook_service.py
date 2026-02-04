from llm.grok_client import call_llm

def generate_toc(context):
    return call_llm([
        {"role": "user", "content": "Create a detailed table of contents for a 20,000-word handbook:\n" + context}
    ])

def generate_section(title, context):
    return call_llm([
        {"role": "user", "content": f"Write a detailed 1200+ word section: {title}\nContext:\n{context}"}
    ])