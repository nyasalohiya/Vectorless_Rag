from fastapi import APIRouter
from pydantic import BaseModel

from VectorlessRag.services.QueryService import process_query

# IMPORT WHOLE MODULE
import VectorlessRag.api.Upload as UploadModule

router = APIRouter()


class QueryRequest(BaseModel):

    question: str


@router.post("/query")
async def query_document(
    request: QueryRequest
):

    # GET UPDATED TREE
    current_tree = UploadModule.CURRENT_TREE

    if current_tree is None:

        return {
            "error": "No document uploaded"
        }

    result = process_query(
        request.question,
        current_tree
    )

    return result