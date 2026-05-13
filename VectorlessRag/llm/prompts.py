def node_selection_prompt(question, nodes):

    return f"""
You are an intelligent document retrieval system.

Your task:
Select the MOST relevant node for answering the question.

The answer may exist:
- in the title
- in the content preview
- in definitions
- in sections

Question:
{question}

Available Nodes:
{nodes}

Return ONLY the best Node ID.

Example:
N003
"""

def answer_prompt(question, context):

    return f"""
Answer the question using ONLY the provided context.

Context:
{context}

Question:
{question}
"""