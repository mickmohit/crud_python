from datetime import datetime
from pydantic import BaseModel
from typing import Optional, ClassVar

# Pydantic model
class BookBase(BaseModel):
    title: str
    description: Optional[str] = None
    author: str
    year: int

class BookCreate(BookBase):
    pass

class BookUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    author: Optional[str] = None
    year: Optional[int] = None

class Book(BookBase):
    id: int

    class config:
        orm_mode =  True
        from_attribute = True # This enables ORM model conversion
#using config: from_Attribute tells below
#"When I give you an ORM object, don't treat it as a dictionary"
#"Instead, access its attributes directly (like db_user.id, db_user.name)"