from typing import List
from pydantic import BaseModel


class RecipeAdditionInfo(BaseModel):
    timeToPrepare: str | None
    difficulty: str | None
    type: str | None

    def __str__(self):
        return f"time_to_prep: {self.timeToPrepare}, difficulty: {self.difficulty}, type: {self.type}"


class RecipeSearchResult(BaseModel):

    recipeId: str
    recipeName: str
    description: str
    additionalInfo: RecipeAdditionInfo
    imageSrc: str

    def __str__(self):
        return f"""recipie_id: {self.recipeId}, recipe_name: {self.recipeName}, description: {self.description},
                additional_info: {self.additionalInfo}, image_src: {self.imageSrc}"""


class SearchRecipies:

    def __init__(self, total: int, total_pages: int, current_page: int, results: List[RecipeSearchResult]):
        self.total = total
        self.total_pages = total_pages
        self.current_page = current_page
        self.results = results

    def __str__(self):
        return f"total: {self.total}, total_pages: {self.total_pages}, current_page: {self.current_page}, recipies: {self.results}"
