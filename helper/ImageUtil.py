import asyncio
import json
import os
from typing import Tuple

import requests
from discord_webhook import DiscordWebhook
from dotenv import load_dotenv
from html2image import Html2Image
from telegram import Bot

from helper import redis_util
from helper.HtmlContentUtil import construct_html
from model.ChanelType import ChanelType
from model.Recipe import Recipe
import shutil

load_dotenv()


def calculate_size(recipe: Recipe) -> Tuple[int, int]:
    """
    Calculate the required size for the recipe based on the number of ingredients and steps.

    Parameters:
    - recipe: A Recipe object containing ingredients and steps.

    Returns:
    - A tuple (width, height) representing the dimensions needed.
    """

    # Base dimensions
    base_width = 1200  # Fixed width
    base_height = 1490  # Fixed height
    # Define estimated heights
    ingredient_base_height = 40  # Estimated height per ingredient item
    min_padding_height = 200  # Minimum padding for margins, headers, etc.

    # Calculate character count for steps
    total_characters = sum(len(step) if len(step) >= 128 else 128 for step in recipe.steps.values())
    # Approximate heights based on character count
    chars_per_line = 128  # Approximate number of characters per line
    line_height = 33  # Approximate height of one line of text
    step_height = (total_characters // chars_per_line) * line_height

    # Calculate height required for ingredients
    ingredient_height = len(recipe.ingredients) * ingredient_base_height

    # Calculate total height needed
    total_height = base_height + ingredient_height + step_height + min_padding_height

    # Ensure height does not exceed specified thresholds
    if total_height > 3508:
        return base_width, 3508

    return base_width, total_height


class ImageUtil:

    @staticmethod
    def send_image_to_telegram(group_id: str, file_path: str):
        TelegramBotHandler.send_file_to_telegram_group(group_id, file_path)

    @staticmethod
    def send_image_discord(file_path: str):
        url = DiscordWebHook.send_file_to_webhook(file_path)
        return url

    @staticmethod
    def delete_image(file_path: str):
        os.remove(file_path)

    @staticmethod
    def generate_image_from_recipe(recipe: Recipe):
        html, css = construct_html(recipe, ChanelType.DISCORD)
        width, height = calculate_size(recipe)
        hti = Html2Image(size=(width, height), output_path=os.getcwd() + os.sep + "recipe_images")

        hti.screenshot(html_str=html, css_str=css, save_as=f'{recipe.name.replace(" ", "_")}.png')
        file_path = os.getcwd() + os.sep + "recipe_images" + os.sep + f'{recipe.name.replace(" ", "_")}.png'

        return file_path



class DiscordWebHook:

    @staticmethod
    def send_file_to_webhook(file_path: str):
        webhook = DiscordWebhook(url=os.getenv("DISCORD_WEBHOOK_URL"), username="Random recipe for today")
        with open(file_path, "rb") as f:
            webhook.add_file(file=f.read(), filename="recipe.jpg")

        webhook.execute()
        return webhook.attachments[0]['url']


class TelegramBotHandler:

    @staticmethod
    def send_file_to_telegram_group(telegram_group_id: str, file_path: str):
        bot = Bot(token=os.getenv("TELEGRAM_API_KEY"))

        async def send_message():
            await bot.send_document(chat_id=telegram_group_id, document=open(file_path, "rb"))

        asyncio.run(send_message())


    @staticmethod
    def save_recipe_to_redis(recipe: Recipe):
        redis_util.send_recipe_to_redis(recipe)