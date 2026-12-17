import os
import pickle

import redis
from dotenv import load_dotenv

from model.Recipe import Recipe

load_dotenv()


def __init__():
    r = redis.Redis(host=os.getenv("REDIS_URL"), port=os.getenv("REDIS_PORT"), username="default", decode_responses=False, password=os.getenv("REDIS_PASSWORD"))
    return r


def send_recipe_to_redis(recipe: Recipe):
    r = __init__()
    r.flushdb()

    recipe_json = pickle.dumps(recipe)
    r.set('daily_recipe', recipe_json)

    recipe_json = r.get('daily_recipe')
    recipe = pickle.loads(recipe_json)
    print(recipe.to_json())

