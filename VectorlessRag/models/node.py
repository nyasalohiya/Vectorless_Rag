from pydantic import BaseModel, Field
from typing import List


class Node(BaseModel):

    id: str
    title: str
    content: str
    pages: List[int]

    children: List['Node'] = Field(default_factory=list)