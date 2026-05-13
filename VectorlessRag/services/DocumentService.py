import json
import os

from VectorlessRag.ingestion.PdfLoader import extract_pdf_text
from VectorlessRag.ingestion.HierarchyBuilder import build_hierarchy

def process_document(file_path: str):

    pages = extract_pdf_text(file_path)

    tree = build_hierarchy(pages)

    filename = os.path.basename(file_path)

    indexes_dir = "VectorlessRag/storage/indexes"

    # auto create indexes folder
    os.makedirs(
        indexes_dir,
        exist_ok=True
    )

    index_path = os.path.join(
        indexes_dir,
        f"{filename}.json"
    )

    # save hierarchy json
    with open(index_path, "w", encoding="utf-8") as f:

        json.dump(
            tree.model_dump(),
            f,
            indent=4,
            ensure_ascii=False
        )

    return tree