from VectorlessRag.models.node import Node

def build_hierarchy(pages):

    root = Node(
        id="ROOT",
        title="ROOT",
        content="",
        pages=[],
        children=[]
    )

    node_counter = 1

    for page_data in pages:

        text = page_data["text"]

        lines = text.split("\n")

        title = lines[0] if lines else f"Page {page_data['page']}"

        content = "\n".join(lines[1:])

        node = Node(
            id=f"N{node_counter:03}",
            title=title,
            content=content,
            pages=[page_data["page"]],
            children=[]
        )

        root.children.append(node)

        node_counter += 1

    return root