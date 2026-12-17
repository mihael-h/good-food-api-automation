from model.CollectionRecipies import CollectionRecipe, CollectionRecipies
from model.Nutrition import Nutrition
from model.Recipe import Recipe
from model.SearchRecipies import RecipeSearchResult
from model.SearchRecipies import SearchRecipies
from model.TimeToCook import TimeToCook
from model.AuthorRecipe import AuthorRecipe
from model.AuthorRecipiesPage import AuthorRecipiesPage
from model.RecipeAuthor import RecipeAuthor

from typing import List
import json
import random


def map_time_to_cook(json_response):

    try:
        timing_hint = json_response['Timing Hint']
    except KeyError:
        timing_hint = None

    try:
        cook = json_response['Cook']
    except KeyError:
        cook = None

    prep = json_response['Prep']

    return TimeToCook(timing_hint, cook, prep)


def map_nutrition(json_response):
    return Nutrition(json_response['kcal'], json_response['sugars'], json_response['salt'], json_response['carbs'], json_response['protein']
                     , json_response['fat'], json_response['saturates'], json_response['fibre'])


def map_author_recipe(json_response):
    return RecipeAuthor(json_response['id'], json_response['name'], json_response['image'])


def map_author_recipes(json_response):
    recipies: List[AuthorRecipe] = [AuthorRecipe(**item) for item in json_response]
    return recipies


def map_search_result_recipies_results(json_response):
    recipies: List[RecipeSearchResult] = [RecipeSearchResult(**item) for item in json_response]
    return recipies

def map_collection_recipies_results(json_response):
    recipies: List[CollectionRecipe] = [CollectionRecipe(**item) for item in json_response]
    return recipies

class Utils:

    @staticmethod
    def map_recipe_object(json_response):
        name = json_response['name']
        image_src = json_response['imageSrc']
        recipe_author = map_author_recipe(json_response['authorRecipe'])
        time_to_cook = map_time_to_cook(json_response['timeToCook'])
        difficulty = json_response['difficulty']
        labels = json_response['labels']
        portions = json_response['portions']
        description = json_response['description']
        nutrition = map_nutrition(json_response['nutrition'])
        ingredients = json_response['ingredients']
        steps = json_response['steps']

        return Recipe(name, image_src, recipe_author, time_to_cook, difficulty, labels, portions, description, nutrition, ingredients, steps)

    @staticmethod
    def map_author_recipies_page(json_response):
        name = json_response['name']
        image = json_response['image']
        position = json_response['position']
        biography = json_response['biography']
        pages = json_response['pages']
        current_page = json_response['currentPage']
        recipes = map_author_recipes(json_response['recipes'])

        return AuthorRecipiesPage(name, image, position, biography, pages, current_page, recipes)

    @staticmethod
    def map_search_recipies_result(json_response):
        total = json_response['total']
        total_pages = json_response["totalPages"]
        current_page = json_response['currentPage']
        results = map_search_result_recipies_results(json_response['results'])

        return SearchRecipies(total, total_pages, current_page, results)

    @staticmethod
    def get_random_collection_id(json_response) -> str:
        collection_ids = json.loads(json_response)
        urls = []
        for subcategories in collection_ids.values():
            urls.extend(subcategories.values())

        return random.choice(urls)

    @staticmethod
    def map_collection_recipies_result(json_response):
        pages = json_response['pages']
        current_page = json_response['currentPage']
        description = json_response['description']
        image = json_response['image']
        results = map_collection_recipies_results(json_response['results'])

        return CollectionRecipies(pages, current_page, description, image, results)
