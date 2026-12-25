from bs4 import BeautifulSoup
import requests
from tg_bot import send_photo
from time import sleep

stopgame_news_url = "https://stopgame.ru/news"
stopgame_news_page = requests.get(stopgame_news_url)
stopgame_news_page.raise_for_status()

stopgame_news_soup = BeautifulSoup(stopgame_news_page.text, features="html.parser")
cards_block = stopgame_news_soup.find('div', id="w0").find ('div').find('div')
last_news_card = stopgame_news_soup.find()
last_news_url = cards_block.find_all('a')[1]["href"]
last_headline_text = cards_block.find_all('a')[1].text
main_page_url = "https://stopgame.ru/"
source_url =f"{main_page_url}{last_news_url}"
# https://stopgame.ru/newsdata/73876/prodazhi_007_first_light_prevysili_5_mln_kopiy
last_news_image = last_news_card.find ('img')
last_news_picture_url = last_news_image["src"]
picture = requests.get(last_news_picture_url)
with open("img/stopgame.png", "wb") as my_file:
    my_file.write(picture.content)


telegram_token = "9179848011:AAHrt4bOwuEsG1gc9VO_xW5S5IDvbD_Ua2s"
id_channel = "@abobic666"
text = f"*{last_headline_text}*\n\n[Ссылка на источник]({source_url})"
with open("last_stopgame_post.txt", "r", encoding="utf8") as my_file:  
  file_contents = my_file.read()
if file_contents != text:
    with open("last_stopgame_post.txt", "w", encoding="utf8") as my_file:
        my_file.write(text)
    send_photo (telegram_token, id_channel, "img/stopgame.png", text)