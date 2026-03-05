from flask import Flask, request, jsonify
import requests
from database import db
from datetime import date
import models
import os

from scheduler import WEBHOOK_URL, iniciar_scheduler
from services.aula_service import buscar_aulas_hoje, gerar_relatorio_semana

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///classflow.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)


@app.route("/")
def home():
    return "ClassFlow está rodando!"


@app.route("/turmas", methods=["POST"])
def criar_turma():
    dados = request.json

    nova_turma = models.Turma(
        nome=dados["nome"],
        materia=dados["materia"],
        dia_semana=dados["dia_semana"],
        horario=dados["horario"]
    )

    db.session.add(nova_turma)
    db.session.commit()

    return jsonify({"mensagem": "Turma criada com sucesso!"})


@app.route("/turmas", methods=["GET"])
def listar_turmas():

    turmas = models.Turma.query.all()

    resultado = [
        {
            "id": turma.id,
            "nome": turma.nome,
            "materia": turma.materia,
            "dia_semana": turma.dia_semana,
            "horario": turma.horario
        }
        for turma in turmas
    ]

    return jsonify(resultado)


@app.route("/confirmar_aula/<int:turma_id>", methods=["POST"])
def confirmar_aula(turma_id):

    turma = models.Turma.query.get_or_404(turma_id)

    hoje = date.today()
    dia_hoje = hoje.weekday()

    if dia_hoje != turma.dia_semana:
        return jsonify({"erro": "Hoje não é o dia dessa turma."}), 400

    aula_existente = models.AulaRealizada.query.filter_by(
        turma_id=turma.id,
        data=hoje
    ).first()

    if aula_existente:
        return jsonify({"erro": "A aula dessa turma já foi registrada hoje."}), 400

    aula = models.AulaRealizada(
        turma_id=turma.id,
        data=hoje
    )

    db.session.add(aula)
    db.session.commit()

    return jsonify({"mensagem": "Aula registrada com sucesso!"})


@app.route("/aulas_hoje", methods=["GET"])
def aulas_hoje():
    return jsonify(buscar_aulas_hoje())


@app.route("/relatorio_semana", methods=["GET"])
def relatorio_semana():
    return jsonify(gerar_relatorio_semana())

@app.route("/health")
def health():
    return {"status": "ok"}

@app.route("/test_discord")
def test_discord():

    embed = {
        "title": "Teste do Class Tracker",
        "description": "Mensagem enviada manualmente pela API.",
        "color": 5763719,
        "fields": [
            {
                "name": "Status",
                "value": "Webhook funcionando.",
                "inline": False
            }
        ]
    }

    requests.post(WEBHOOK_URL, json={"embeds": [embed]})

    return {"mensagem": "Teste enviado para o Discord!"}

if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    if os.environ.get("WERKZEUG_RUN_MAIN") == "true":
        iniciar_scheduler(app)

    app.run(debug=True)