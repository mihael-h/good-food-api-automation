from pydantic import BaseModel


class AuthorRecipe(BaseModel):
    id: str
    name: str
    image: str
