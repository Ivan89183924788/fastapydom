from pydantic import BaseModel,Field
from schemas.company import Company

class Person(BaseModel):
    # name:str
    # age:int|None=None
    # name:str=Field(default="Undefined",min_length=3,max_length=20)
    # age:int=Field(default=18,ge=18,lt=111)
    # name: str=Field(default="Undefined",min_length=3,max_length=20)
    # language: list=[]
    # name: str = Field(default="Undefined", min_length=3, max_length=20)
    # language: list = ["Python", "Java","C++"]
    name: str = Field(default="Undefined", min_length=3, max_length=20)
    company:Company
