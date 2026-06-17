'''
    HINTS BY @STUDYHAXER(HAFIZ ATTA UR RAHMAN)
    MOVE YOU PYDANTIC VALIDATOR IN SCHEMAS
'''
from pydantic import BaseModel
from typing import Optional
class NoteCreate(BaseModel):
    title: str
    content: str
    is_important: bool = False
class NoteUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    is_important: Optional[bool] = None
class NoteOut(BaseModel):
    id: int
    title: str
    content: str
    is_important: bool
    class Config:
        orm_mode = True 