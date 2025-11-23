from pydantic import BaseModel

from pydantic import BaseModel

class PostCreate(BaseModel):
    caption: str

class PostResponse(BaseModel):
    id: str
    caption: str
    url: str
    file_type: str
    file_name: str
    created_at: str
