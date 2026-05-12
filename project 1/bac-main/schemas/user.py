from pydantic import BaseModel,Field
from typing import Optional

class usercreate(BaseModel):
    name:str=Field(min_length=3, max_length=50)
    password:str=Field(min_length=6)

    class config():
        orm_mode=True
    


