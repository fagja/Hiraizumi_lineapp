import os
import bs4  # スクレイピング
import requests  # LINEへリクエスト
import urllib.parse
import re
from linebot import LineBotApi
from linebot.models import TextSendMessage
from dotenv import load_dotenv
import datetime

# env読み込み
load_dotenv()

line_bot_api = LineBotApi(os.environ["ACCESS_TOKEN"])


def send_message(links, titles, date):

    # メッセージといわて防災情報ポータルのリンクを送る
    line_bot_api.broadcast(
        TextSendMessage(text=f"【{date}HP更新】\n{titles}\n{links}"),
    )


def get_date():
    dt_now = datetime.datetime.now()
    return dt_now.strftime("%Y年%m月%d日")


# スクレイピングして最新ブログタイトル、リンクの抽出
def get_latest_blog_titles():
    res = requests.get("https://www.town.hiraizumi.iwate.jp/")

    # レスポンスのHTMLからBeautifulSoupのオブジェクトを作成する
    soup = bs4.BeautifulSoup(res.text, "html.parser")

    # divタグを指定し、すべて取得
    tags = soup.find_all("div", class_="attentionContent")

    # 記事のリンク、タイトルを格納する配列を定義
    links = []
    titles = []

    for i in range(1, 6, 2):
        link_ref = tags[0].contents[1].contents[i].contents[1].attrs["href"]
        full_link = urllib.parse.urljoin(
            "https://www.town.hiraizumi.iwate.jp/", link_ref
        )
        links.append(full_link)

        title = tags[0].contents[1].contents[i].contents[1].contents[0]
        title = title.replace("\t", "")
        title = title.replace("\n", "")
        titles.append(title)

        return links, titles


# 各リンクから更新日を抽出
def get_update_date(links):

    dates = []
    for link in links:
        res = requests.get(link)

        # レスポンスのHTMLからBeautifulSoupのオブジェクトを作成する
        soup = bs4.BeautifulSoup(res.text, "html.parser")

        # divタグを指定し、すべて取得
        div_tags = soup.find("div", class_="contentDate")
        div_tag_texts = div_tags.text
        div_tag_texts = div_tag_texts.replace("\t", "")
        div_tag_texts = div_tag_texts.replace("\n", "")
        div_tag_texts = div_tag_texts.replace("\xa0", "")

        p = r"更新日:(.*)"  # 「更新日: 」の後ろにある日付だけを抽出する
        m = re.search(p, div_tag_texts)
        update_date = m.group(1)

        dates.append(update_date)

    return dates


def check_for_notification(links, titles, update_date):
    date = get_date()

    count = -1
    for i in update_date:
        count = count + 1
        if i == date:
            send_message(links[count], titles[count], date)


def main():
    result = get_latest_blog_titles()
    links = result[0]
    titles = result[1]
    update_date = get_update_date(links)
    check_for_notification(links, titles, update_date)


if __name__ == "__main__":
    main()
