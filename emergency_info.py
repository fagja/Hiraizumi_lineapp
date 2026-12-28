import os
import bs4
from linebot import LineBotApi
from linebot.models import TextSendMessage
from dotenv import load_dotenv
import requests
import datetime

# env読み込み
load_dotenv()

line_bot_api = LineBotApi(os.environ["ACCESS_TOKEN"])


def send_message(message):
    date = get_date()
    # メッセージといわて防災情報ポータルのリンクを送る
    line_bot_api.broadcast(
        TextSendMessage(
            text=f"【{date}気象情報】\n{message}\nhttps://iwate.secure.force.com/"
        ),
    )


def get_date():
    dt_now = datetime.datetime.now()
    return dt_now.strftime("%Y年%m月%d日")


def main():
    res = requests.get("https://iwate.secure.force.com/")

    # レスポンスのHTMLからBeautifulSoupのオブジェクトを作成する
    soup = bs4.BeautifulSoup(res.text, "html.parser")

    # tdタグを指定し、地域名を取得
    data = soup.find_all("td", class_="meteL")
    location_text = [location.text for location in data]

    # 平泉が全体の何番目に出てくるかを取得
    count = 0
    for i in location_text:
        count = count + 1
        if i.strip() == "平泉町":
            break

    # divタグを指定し、各地域の警報情報すべて取得
    data2 = soup.find_all("td", class_="meteR")

    # 緊急度
    emergency_level = data2[count - 1].contents[1].attrs["class"][1]

    # 出力メッセージ
    message = data2[count - 1].contents[1].contents[0]

    # 警報発表中の時のみメッセージを送信（# "MeteWarn"）
    if emergency_level == "MeteWarn":
        send_message(message)


if __name__ == "__main__":
    main()
