import os
from linebot import LineBotApi
from linebot.models import (
    RichMenu,
    RichMenuArea,
    RichMenuBounds,
    RichMenuSize,
    URIAction,
)
from linebot.models.actions import PostbackAction
from dotenv import load_dotenv

# env読み込み
load_dotenv()

line_bot_api = LineBotApi(os.environ["ACCESS_TOKEN"])

rich_menu_to_create = RichMenu(
    size=RichMenuSize(width=2500, height=1686),
    selected=True,
    name="richmenu",
    chat_bar_text="メニュー",
    areas=[
        RichMenuArea(
            bounds=RichMenuBounds(x=0, y=0, width=833, height=843),
            action=URIAction(
                label="corona_news",
                uri="https://www.town.hiraizumi.iwate.jp/index.cfm/1,0,156,html",
            ),
        ),
        RichMenuArea(
            bounds=RichMenuBounds(x=833, y=0, width=833, height=843),
            action=URIAction(
                label="public_news",
                uri="https://www.town.hiraizumi.iwate.jp/index.cfm/27,0,140,html",
            ),
        ),
        RichMenuArea(
            bounds=RichMenuBounds(x=1667, y=0, width=833, height=843),
            action=URIAction(
                label="medical",
                uri="https://www.town.hiraizumi.iwate.jp/index.cfm/1,1605,146,html#ContentWrapper",
            ),
        ),
        RichMenuArea(
            bounds=RichMenuBounds(x=0, y=843, width=833, height=843),
            action=URIAction(
                label="disaster_prevention",
                uri="https://www.town.hiraizumi.iwate.jp/index.cfm/1,1669,146,html#ContentWrapper",
            ),
        ),
        RichMenuArea(
            bounds=RichMenuBounds(x=833, y=843, width=833, height=843),
            action=URIAction(
                label="homepage",
                uri="https://www.town.hiraizumi.iwate.jp/index.cfm/1,html",
            ),
        ),
        RichMenuArea(
            bounds=RichMenuBounds(x=1667, y=843, width=833, height=843),
            action=URIAction(
                label="garbage",
                uri="https://www.town.hiraizumi.iwate.jp/index.cfm/1,1725,146,html#ContentWrapper",
            ),
        ),
    ],
)

richMenuId = line_bot_api.create_rich_menu(rich_menu=rich_menu_to_create)

with open("image.png", "rb") as f:
    line_bot_api.set_rich_menu_image(richMenuId, "image/png", f)


line_bot_api.set_default_rich_menu(richMenuId)
