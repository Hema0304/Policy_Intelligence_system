from transformers import pipeline
from src.retriever import load_vectorstore
from src.prompts import build_prompt

generator = pipeline(
    "text-generation",
    model="distilgpt2",
    max_new_tokens=200,
    do_sample=False
)

def analyze_policy(selected_policy, query):
    db = load_vectorstore()

    if selected_policy != "None":
        docs = db.similarity_search(
            query,
            k=4,
            filter={"source": selected_policy}
        )
    else:
        docs = db.similarity_search(query, k=4)

    context = "\n".join([d.page_content for d in docs])

    prompt = build_prompt(context, query)

    response = generator(prompt)[0]["generated_text"]

    answer = response.replace(prompt, "").strip()

    sources = [
        {
            "policy": d.metadata.get("source", "Unknown"),
            "content": d.page_content[:300] + "..."
        }
        for d in docs
    ]

    return answer, sources


def compare_policies(query):
    db = load_vectorstore()
    docs = db.similarity_search(query, k=6)

    context = "\n".join([d.page_content for d in docs])

    prompt = f"""
Compare different policies based on:

{query}

Context:
{context}

Give a structured comparison.
"""

    response = generator(prompt)[0]["generated_text"]
    answer = response.replace(prompt, "").strip()

    return answer