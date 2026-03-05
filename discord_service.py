import requests
import os

WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK")


def enviar_para_discord(mensagem):
    data = {
        "content": mensagem
    }

    requests.post(WEBHOOK_URL, json=data)