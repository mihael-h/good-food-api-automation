import requests
from pytest import fixture
from typing import Generator
from playwright.sync_api import Playwright, APIRequestContext
import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv('BBC_GOOD_FOOD_API_BASE_URL')
X_AUTH_HEADER = os.getenv('X_AUTH')
BBC_THERMS_OF_SERVICE_URL = "https://www.immediate.co.uk/terms-and-conditions/"


@fixture(scope="session")
def base_url():
    return BASE_URL


@fixture(scope="session")
def api_context(playwright: Playwright) -> Generator[APIRequestContext, None, None]:
    headers = {
        "Accept": "application/json",
        "X-Authentication-Secret": X_AUTH_HEADER
    }
    request_context = playwright.request.new_context(
        base_url=BASE_URL, extra_http_headers=headers
    )
    yield request_context
    request_context.dispose()


@fixture(scope="session")
def api_requests():
    response = requests.get(url=BASE_URL + "/recipe/random", headers={
        "Accept": "application/json",
        "X-Authentication-Secret": X_AUTH_HEADER
    })

    return response


@fixture(scope="session")
def api_context_therms_of_service(playwright: Playwright) -> Generator[APIRequestContext, None, None]:
    headers = {
        "Accept": "application/json",
    }
    request_context = playwright.request.new_context(
        base_url=BBC_THERMS_OF_SERVICE_URL, extra_http_headers=headers
    )
    yield request_context
    request_context.dispose()
