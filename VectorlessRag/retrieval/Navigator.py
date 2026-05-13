from VectorlessRag.llm.prompts import node_selection_prompt
from VectorlessRag.llm.GeminiClient import ask_gemini


def find_relevant_node(question, root):

    node_descriptions = []

    for node in root.children:

        preview = node.content[:500]

        node_descriptions.append(
            f"""
Node ID: {node.id}

Title:
{node.title}

Preview:
{preview}
"""
        )

    prompt = node_selection_prompt(
        question,
        node_descriptions
    )

    result = ask_gemini(prompt)

    selected_id = result.strip()

    for node in root.children:

        if node.id.lower() in selected_id.lower():

            return node

    return None