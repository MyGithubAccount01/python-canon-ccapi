from pydantic import BaseModel

class Copyright(BaseModel):
    copyright: str #Copyright holder name

class Author(BaseModel):
    author: str #Author name

class Owner(BaseModel):
    owner: str #Owner name

class Nickname(BaseModel):
    nickname: str #Nickname