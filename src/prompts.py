def build_prompt(context, query):
    return f"""
You are a policy analyst.

Use ONLY the context below to answer.

Context:
{context}

Question:
{query}

Give a clear, structured answer.
"""