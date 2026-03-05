from apscheduler.schedulers.background import BackgroundScheduler
from dotenv import load_dotenv
import requests
import os
from services.aula_service import buscar_aulas_hoje, gerar_relatorio_semana

load_dotenv()

WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK")


def enviar_aulas_hoje(app):

    with app.app_context():
        turmas = buscar_aulas_hoje()

    if not turmas:
        embed = {
            "title": "📚 Aulas de Hoje",
            "description": "Hoje não há aulas programadas.",
            "color": 16776960
        }

    else:
        fields = []

        for turma in turmas:
            fields.append({
                "name": turma["turma"],
                "value": f"Matéria: {turma['materia']}\nHorário: {turma['horario']}",
                "inline": False
            })

        embed = {
            "title": "📚 Aulas de Hoje",
            "color": 3447003,
            "fields": fields
        }

    requests.post(WEBHOOK_URL, json={"embeds": [embed]})


def enviar_relatorio(app):

    with app.app_context():
        dados = gerar_relatorio_semana()

    embed = {
        "title": "📊 Relatório da Semana",
        "color": 5763719,
        "fields": [
            {"name": "Turmas", "value": str(dados["total_turmas"]), "inline": True},
            {"name": "Aulas previstas", "value": str(dados["aulas_previstas_semana"]), "inline": True},
            {"name": "Aulas realizadas", "value": str(dados["aulas_realizadas"]), "inline": True},
            {"name": "Pendentes", "value": str(dados["aulas_pendentes"]), "inline": True}
        ]
    }

    requests.post(WEBHOOK_URL, json={"embeds": [embed]})


def iniciar_scheduler(app):

    scheduler = BackgroundScheduler()

    scheduler.add_job(
        enviar_aulas_hoje,
        "cron",
        args=[app],
        day_of_week="mon-fri",
        hour=9,
        minute=0 # minute="*/1" para testes
    )

    scheduler.add_job(
        enviar_relatorio,
        "cron",
        args=[app],
        day_of_week="sun",
        hour=9,
        minute=0
    )

    scheduler.start()

    print("Scheduler iniciado!")