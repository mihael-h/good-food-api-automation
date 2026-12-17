import smtplib, ssl
from email.mime.image import MIMEImage
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from helper.ImageUtil import ImageUtil, TelegramBotHandler
from model.ChanelType import ChanelType
from model.Recipe import Recipe
from helper.HtmlContentUtil import construct_html

import os
from dotenv import load_dotenv

load_dotenv()

sender_email = os.getenv("SENDER_EMAIL")
receiver_email = os.getenv("RECEIVER_EMAIL")
password = os.getenv("EMAIL_PASSWORD")


def _get_message():
    message = MIMEMultipart("alternative")
    message["Subject"] = "Here is your recipie for today"
    message["From"] = sender_email
    message["To"] = receiver_email

    return message


class EmailUtil:

    @staticmethod
    def send_recipe_to_chanel(recipe: Recipe, chanel_type: ChanelType):
        message = _get_message()
        file_path = ImageUtil.generate_image_from_recipe(recipe)

        if chanel_type == ChanelType.DISCORD:
            ImageUtil.send_image_discord(file_path)
            ImageUtil.delete_image(file_path)
            return
        elif chanel_type == ChanelType.TELEGRAM:
            ImageUtil.send_image_to_telegram(os.getenv("TELEGRAM_CHAT_ID"), file_path)
            ImageUtil.delete_image(file_path)
            TelegramBotHandler.save_recipe_to_redis(recipe)
            return
        elif chanel_type == ChanelType.EMAIL_IMAGE_ONLY:
            url = ImageUtil.send_image_discord(file_path)
            part = MIMEText(construct_html(recipe, chanel_type, url), "html")
            message.attach(part)

        elif chanel_type == ChanelType.EMAIL_HTML:
            with open(file_path, 'rb') as f:
                img_data = f.read()

            image = MIMEImage(img_data, name=f'{recipe.name.replace(" ", "_")}.png')
            message.attach(image)
            part = MIMEText(construct_html(recipe, chanel_type), "html")
            message.attach(part)

        context = ssl.create_default_context()
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
            server.login(sender_email, password)
            server.sendmail(
                sender_email, receiver_email, message.as_string()
            )

        ImageUtil.delete_image(file_path)
