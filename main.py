from fastapi import FastAPI

from VectorlessRag.api.Upload import router as upload_router
from VectorlessRag.api.Query import router as query_router

app = FastAPI(
    title="Vectorless RAG"
)

app.include_router(upload_router)
app.include_router(query_router)

# @app.get("/")

# async def root():

#     return {
#         "message": "Vectorless RAG Running"
#     }
