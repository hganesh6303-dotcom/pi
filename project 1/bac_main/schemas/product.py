from pydantic import BaseModel,Field
from typing import Optional

class ProductCreate(BaseModel):
    name:str=Field(min_length=3, max_length=50)
    price:float=Field(gt=0.00)
    category_id:int=Field(gt=0)
    stock:int=Field(gt=0)
    description:Optional[str]=None

    

    


