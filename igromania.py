from bs4 import BeautifulSoup
import requests
from tg_bot import send_message
from tg_bot import send_photo
from time import sleep


igromania_news_url = "https://www.igromania.ru/news/"
igromania_news_page = requests.get(igromania_news_url)
igromania_news_page.raise_for_status() 

igromania_news_soup = BeautifulSoup(igromania_news_page.text, features="html.parser")
last_news_card = igromania_news_soup.find('div', class_="ShelfCard_card__GrWrN")
last_news_headline = last_news_card.find('h3').text
relative_source_url = last_news_card.find('a')["href"]
igromania_main_url = ("https://www.igromania.ru")
source_url =f"{igromania_main_url}{relative_source_url}"
print(last_news_headline)
print(source_url)


last_news_page = requests.get(source_url)
last_news_page_soup = BeautifulSoup(last_news_page.text, features="html.parser")
news_png = last_news_page_soup.find('img', class_="MaterialCommonImage_picture__Z_3EU")
news_picture_url = news_png["src"]
picture = requests.get(news_picture_url)
with open("img/igromania.png", "wb") as my_file:
    my_file.write(picture.content)


telegram_token = "9179848011:AAHrt4bOwuEsG1gc9VO_xW5S5IDvbD_Ua2s"
id_channel = "@abobic666"
text = f"*{last_news_headline}*\n\n[Ссылка на источник]({source_url})"
with open("last_igromania_post.txt", "r", encoding="utf8") as my_file:  
  file_contents = my_file.read()
if file_contents != text:
    with open("last_igromania_post.txt", "w", encoding="utf8") as my_file:
        my_file.write(text)
    send_photo (telegram_token, id_channel, "img/igromania.png", text)
