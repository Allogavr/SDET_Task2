from pydantic import BaseModel
from typing import Optional, List

class AdditionRequest(BaseModel):
    additional_info: Optional[str] = None
    additional_number: Optional[int] = None

class Entity(BaseModel):
    id: int
    title: str
    verified: bool
    important_numbers: List[int]
    addition: AdditionRequest

class EntityListResponse(BaseModel):
    entity: List[Entity]

class EntityCreate(BaseModel):
    addition: AdditionRequest
    important_numbers: List[int]
    title: str
    verified: bool

class EntityUpdate(BaseModel):
    addition: Optional[AdditionRequest] = None
    important_numbers: Optional[List[int]] = None
    title: Optional[str] = None
    verified: Optional[bool] = None
