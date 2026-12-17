import random

import pytest

from helper.EmailUtil import EmailUtil
from helper.Utils import Utils
from helper.Constants import RECIPIES_SEARCH_QUERIES
from model.ChanelType import ChanelType


def search_recipies_random_query(api_context):
    query = random.choice(RECIPIES_SEARCH_QUERIES)
    search_response = api_context.get(f"/search?query={query}")
    assert search_response.ok

    return search_response


def get_random_collection_response(api_context):
    collections_ids_response = api_context.get("/categories-collections-ids")
    assert collections_ids_response.ok

    collection_id = Utils.get_random_collection_id(collections_ids_response.text())
    collection_recipes_response = api_context.get(f"/collection/{collection_id}/recipes")
    assert collection_recipes_response.ok

    return collection_recipes_response

def test_get_random_recipe_endpoint(api_requests):
    response = api_requests
    assert response.ok

    recipe_result = Utils.map_recipe_object(response.json())

    assert recipe_result.name is not None
    assert recipe_result.description is not None
    assert recipe_result.image_src is not None
    print(recipe_result.image_src)
    assert recipe_result.nutrition.fibre is not None
    assert recipe_result.nutrition.carbs is not None
    assert recipe_result.nutrition.salt is not None
    assert recipe_result.nutrition.kcal is not None
    assert recipe_result.nutrition.fat is not None
    assert recipe_result.nutrition.saturates is not None
    assert recipe_result.nutrition.protein is not None
    assert (recipe_result.time_to_cook.cook is None
            or type(recipe_result.time_to_cook.cook) is str)
    assert (recipe_result.time_to_cook.timing_hint is None
            or type(recipe_result.time_to_cook.timing_hint) is str)
    assert recipe_result.time_to_cook.prep is not None
    assert recipe_result.steps is not None
    assert recipe_result.portions is None or type(recipe_result.portions) is str
    if recipe_result.recipe_author:
        assert recipe_result.recipe_author.name is not None
        assert recipe_result.recipe_author.id is not None

    EmailUtil.send_recipe_to_chanel(recipe_result, ChanelType.TELEGRAM)


@pytest.mark.skip(reason="Future is deprecated in the API")
def test_get_autor_recipes_endpoint(api_context):
    response = api_context.get("/recipe/random")
    random_recipe = Utils.map_recipe_object(response.json())
    assert response.ok

    author_recipes_response = api_context.get(f"/author/{random_recipe.recipe_author.id}/recipes")
    assert author_recipes_response.ok

    author_recipies_page = Utils.map_author_recipies_page(author_recipes_response.json())
    assert author_recipies_page.name is not None and type(author_recipies_page.name) is str
    assert author_recipies_page.image is None or type(author_recipies_page.image) is str
    assert author_recipies_page.position is None or type(author_recipies_page.position) is str
    assert author_recipies_page.biography is None or type(author_recipies_page.biography) is str
    assert author_recipies_page.pages is not None and type(author_recipies_page.pages) is int
    assert author_recipies_page.current_page is not None and type(author_recipies_page.current_page) is int

    recipes = author_recipies_page.recipes

    assert len([x.name for x in recipes if x.name is not None and type(x.name) is str]) == len(recipes)
    assert len([x.id for x in recipes if x.id is not None and type(x.id) is str]) == len(recipes)
    assert len([x.image for x in recipes if x.image is not None and type(x.image) is str]) == len(recipes)


@pytest.mark.skip(reason="Future is deprecated in the API")
def test_get_author_recipies_second_page_if_exists(api_context):
    response = api_context.get("/recipe/random")
    random_recipe = Utils.map_recipe_object(response.json())
    assert response.ok

    author_recipes_response = api_context.get(f"/author/{random_recipe.recipe_author.id}/recipes")
    assert author_recipes_response.ok

    author_recipies_page = Utils.map_author_recipies_page(author_recipes_response.json())

    if author_recipies_page.pages > 1:
        author_recipes_response = api_context.get(
            f"/author/{random_recipe.recipe_author.id}/recipes?page={random.randint(2, author_recipies_page.pages)}")
        assert author_recipes_response.ok

        recipes = author_recipies_page.recipes

        assert len([x.name for x in recipes if x.name is not None and type(x.name) is str]) == len(recipes)
        assert len([x.id for x in recipes if x.id is not None and type(x.id) is str]) == len(recipes)
        assert len([x.image for x in recipes if x.image is not None and type(x.image) is str]) == len(recipes)
    else:
        print("Pages are not more than 1")


def test_search_recipe_by_query(api_context):
    search_response = search_recipies_random_query(api_context)
    search_result_page = Utils.map_search_recipies_result(search_response.json())

    assert search_result_page.total is not None and type(search_result_page.total_pages) is int
    assert search_result_page.total_pages is not None and type(search_result_page.total_pages) is int
    assert search_result_page.current_page is not None and search_result_page.current_page == 1
    assert len(search_result_page.results) > 0


def test_search_results_recipies_fields(api_context):
    search_response = search_recipies_random_query(api_context)
    search_result_page = Utils.map_search_recipies_result(search_response.json())

    for recipe in search_result_page.results:
        assert recipe.recipeId is not None and type(recipe.recipeId) is str
        assert recipe.recipeName is not None and type(recipe.recipeName) is str
        assert recipe.description is not None and type(recipe.description) is str


def test_search_recipies_navigate_to_second_page(api_context):
    query = random.choice(RECIPIES_SEARCH_QUERIES)
    search_response = api_context.get(f"/search?query={query}")

    assert search_response.ok

    search_result_page = Utils.map_search_recipies_result(search_response.json())

    current_page = search_result_page.current_page
    recipies_on_current_page = search_result_page.results

    if search_result_page.total_pages > 1:
        search_response = api_context.get(
            f"/search?query={query}&page={random.randrange(2, search_result_page.total_pages + 1)}")
        assert search_response.ok
        search_result_page = Utils.map_search_recipies_result(search_response.json())

        assert current_page != search_result_page.current_page
        assert len([x for x in recipies_on_current_page if x in search_result_page.results]) == 0


def test_get_recipe_by_id(api_context):
    search_response = search_recipies_random_query(api_context)
    search_result_page = Utils.map_search_recipies_result(search_response.json())
    recipies = search_result_page.results

    random_recipe = recipies[random.randrange(1, len(recipies))]
    recipe_info_response = api_context.get(f"/recipe/{random_recipe.recipeId}")

    assert recipe_info_response.ok


def test_collection_recipies(api_context):
    collection_recipes_response = get_random_collection_response(api_context)
    collection_recipies = Utils.map_collection_recipies_result(collection_recipes_response.json())

    assert collection_recipies.pages is not None and type(collection_recipies.pages) is int
    assert collection_recipies.current_page is not None and collection_recipies.current_page == 1
    assert collection_recipies.image is None or type(collection_recipies.image) is str
    assert len(collection_recipies.results) > 0


def test_collection_recipies_results_fields(api_context):
    collection_recipes_response = get_random_collection_response(api_context)
    collection_recipies = Utils.map_collection_recipies_result(collection_recipes_response.json())
    recipies = collection_recipies.results

    for recipe in recipies:
        assert recipe.recipeId is not None and type(recipe.recipeId) is str
        assert recipe.recipeName is not None and type(recipe.recipeName) is str
        assert recipe.description is not None and type(recipe.description) is str
        assert recipe.imageSrc is not None and type(recipe.imageSrc) is str
        assert len(recipe.hints) > 0


def test_collection_recipies_fetch_random_page(api_context):
    collections_ids_response = api_context.get("/categories-collections-ids")
    assert collections_ids_response.ok

    collection_id = Utils.get_random_collection_id(collections_ids_response.text())
    collection_recipes_response = api_context.get(f"/collection/{collection_id}/recipes")
    assert collection_recipes_response.ok

    collection_recipies = Utils.map_collection_recipies_result(collection_recipes_response.json())

    if collection_recipies.pages > 1:
        collection_recipes_response = api_context.get(
            f"/collection/{collection_id}/recipes?page={random.randrange(2, collection_recipies.pages + 1)}")
        assert collection_recipes_response.ok
        collection_recipies = Utils.map_collection_recipies_result(collection_recipes_response.json())
        assert len(collection_recipies.results) > 0


def test_therms_of_service_bbc_does_not_contains_scrape_or_craw_word(api_context_therms_of_service):
    response = api_context_therms_of_service.get("")
    text_content = response.text().lower()

    assert "scrape" not in text_content
    assert "craw" not in text_content
    assert "automation" not in text_content
