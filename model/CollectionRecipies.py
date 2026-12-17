from typing import List
from pydantic import BaseModel


class CollectionRecipe(BaseModel):
    recipeId: str
    recipeName: str
    description: str
    hints: List[str]
    imageSrc: str


class CollectionRecipies:

    def __init__(self, pages: int, current_page: int, description: str, image: str, results: List[CollectionRecipe]):
        self.pages = pages
        self.current_page = current_page
        self.description = description
        self.image = image
        self.results = results
