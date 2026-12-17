import json

from model.TimeToCook import TimeToCook
from model.Nutrition import Nutrition
from model.RecipeAuthor import RecipeAuthor


class Recipe:

    def __init__(self, name: str, image_src: str, recipe_author: RecipeAuthor, time_to_cook: TimeToCook, difficulty: str, labels: list, portions: str, description: str, nutrition : Nutrition, ingredients: list, steps: dict):
        self.steps = steps
        self.ingredients = ingredients
        self.description = description
        self.portions = portions
        self.labels = labels
        self.difficulty = difficulty
        self.time_to_cook = time_to_cook
        self.recipe_author = recipe_author
        self.image_src = image_src
        self.name = name
        self.nutrition = nutrition

    def to_json(self):
        return json.dumps(
            self,
            default=lambda o: o.__dict__,
            sort_keys=True,
            indent=0)
