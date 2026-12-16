import requests

def send_message(chat_id, text, telegram_token):
    url = f"https://api.telegram.org/bot{telegram_token}/sendMessage"
    params = {
    "chat_id": chat_id,
    "text": text,
    "parse_mode": "Markdown",
    "link_preview_options": {
    "is_disabled":True}
    }
    response = requests.post(url, params=params)
    response.raise_for_status()

def send_photo(token, chat_id, image_path, text):
    url = f"https://api.telegram.org/bot{token}/sendPhoto"

    data = {"chat_id": chat_id, "caption": text, "parse_mode": "Markdown"}

    with open(image_path, "rb") as image:
        response = requests.post(
            url,
            data=data,
            files={"photo": image},
        )

