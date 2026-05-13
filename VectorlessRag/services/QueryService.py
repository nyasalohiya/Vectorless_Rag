from VectorlessRag.retrieval.Navigator import find_relevant_node
from VectorlessRag.retrieval.ReasoningEngine import build_reasoning_steps

from VectorlessRag.llm.GeminiClient import ask_gemini
from VectorlessRag.llm.prompts import answer_prompt

def process_query(question, tree):

    node = find_relevant_node(question, tree)

    if not node:

        return {
            "answer": "No relevant information found.",
            "reasoning": []
        }

    prompt = answer_prompt(
        question,
        node.content
    )

    answer = ask_gemini(prompt)

    reasoning = build_reasoning_steps(node)

    return {
        "answer": answer,
        "reasoning": reasoning,
        "selected_node": node
    }