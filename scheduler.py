from apscheduler.schedulers.background import BackgroundScheduler
from dotenv import load_dotenv
import requests
import os

from services.aula_service import buscar_aulas_hoje, gerar_relatorio_semana

load_dotenv()

WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK")


def enviar_aulas_hoje():

    turmas = buscar_aulas_hoje()

    if not turmas:
        embed = {
            "title": "📚 Aulas de Hoje",
            "description": "Hoje não há aulas programadas.",
            "color": 5814783,
            "footer": {
                "text": "ClassFlow • Sistema de gestão de aulas"
            }
        }

        requests.post(WEBHOOK_URL, json={"embeds": [embed]})
        return

    embed = {
        "title": "📚 Aulas de Hoje",
        "color": 5814783,
        "fields": [],
        "footer": {
            "text": "ClassFlow • Sistema de gestão de aulas"
        }
    }

    for turma in turmas:
        embed["fields"].append({
            "name": turma["turma"],
            "value": f"Matéria: {turma['materia']}\nHorário: {turma['horario']}",
            "inline": False
        })

    requests.post(WEBHOOK_URL, json={"embeds": [embed]})


def enviar_relatorio():

    dados = gerar_relatorio_semana()

    embed = {
        "title": "📊 Relatório da Semana",
        "color": 3447003,
        "fields": [
            {
                "name": "Total de Turmas",
                "value": str(dados["total_turmas"]),
                "inline": True
            },
            {
                "name": "Aulas Previstas",
                "value": str(dados["aulas_previstas_semana"]),
                "inline": True
            },
            {
                "name": "Aulas Realizadas",
                "value": str(dados["aulas_realizadas"]),
                "inline": True
            },
            {
                "name": "Pendentes",
                "value": str(dados["aulas_pendentes"]),
                "inline": True
            }
        ],
        "footer": {
            "text": "ClassFlow • Sistema de gestão de aulas"
        }
    }

    requests.post(WEBHOOK_URL, json={"embeds": [embed]})


def iniciar_scheduler():

    scheduler = BackgroundScheduler()

    # Seg–Sex 9h
    scheduler.add_job(
        enviar_aulas_hoje,
        "cron",
        day_of_week="mon-fri",
        hour=9,
        minute=0
    )

    # Domingo 9h
    scheduler.add_job(
        enviar_relatorio,
        "cron",
        day_of_week="sun",
        hour=9,
        minute=0
    )

    scheduler.start()