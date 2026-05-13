from VectorlessRag.models.ReasoningStep import ReasoningStep

def build_reasoning_steps(node):

    steps = []

    steps.append(
        ReasoningStep(
            step=1,
            action="Fetch Node",
            details=f"Selected {node.id} - {node.title}"
        )
    )

    steps.append(
        ReasoningStep(
            step=2,
            action="Analyze Content",
            details="Reading node content for answer generation"
        )
    )

    return steps