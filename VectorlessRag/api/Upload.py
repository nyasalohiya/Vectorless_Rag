import os
import shutil

from fastapi import APIRouter, UploadFile, File

from VectorlessRag.services.DocumentService import process_document

router = APIRouter()

CURRENT_TREE = None


def clean_filename(filename: str):

    return filename.replace(" ", "_")


@router.post("/upload")
async def upload_pdf(
    file: UploadFile = File(...)
):

    global CURRENT_TREE

    documents_dir = "VectorlessRag/storage/documents"

    # auto create folder
    os.makedirs(
        documents_dir,
        exist_ok=True
    )

    safe_filename = clean_filename(
        file.filename
    )

    file_path = os.path.join(
        documents_dir,
        safe_filename
    )

    # save uploaded file
    with open(file_path, "wb") as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )

    # process document
    CURRENT_TREE = process_document(
        file_path
    )

    return {
        "message": "PDF uploaded successfully",
        "filename": safe_filename,
        "nodes": len(CURRENT_TREE.children)
    }