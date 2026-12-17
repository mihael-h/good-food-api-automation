from enum import Enum


class ChanelType(Enum):

    DISCORD = 0,
    EMAIL_HTML = 1,
    EMAIL_IMAGE_ONLY = 2,
    TELEGRAM = 3