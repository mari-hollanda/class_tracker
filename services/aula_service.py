from datetime import date, timedelta
from models import Turma, AulaRealizada
from database import db


def buscar_aulas_hoje():

    hoje = date.today().weekday()

    turmas = Turma.query.filter_by(dia_semana=hoje).all()

    resultado = []

    for turma in turmas:
        resultado.append({
            "turma": turma.nome,
            "materia": turma.materia,
            "horario": turma.horario
        })

    return resultado


def gerar_relatorio_semana():

    hoje = date.today()
    inicio_semana = hoje - timedelta(days=hoje.weekday())

    total_turmas = Turma.query.count()

    aulas_realizadas = AulaRealizada.query.filter(
        AulaRealizada.data >= inicio_semana
    ).count()

    aulas_previstas = total_turmas
    aulas_pendentes = aulas_previstas - aulas_realizadas

    return {
        "total_turmas": total_turmas,
        "aulas_previstas_semana": aulas_previstas,
        "aulas_realizadas": aulas_realizadas,
        "aulas_pendentes": aulas_pendentes
    }