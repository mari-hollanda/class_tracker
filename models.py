from database import db
from datetime import date

class Turma(db.Model):
    __tablename__ = "turmas"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    materia = db.Column(db.String(100), nullable=False)
    dia_semana = db.Column(db.Integer, nullable=False)  # 0 = segunda
    horario = db.Column(db.String(5), nullable=False)

    def __repr__(self):
        return f"<Turma {self.nome}>"
    
class AulaRealizada(db.Model):
    __tablename__ = "aulas_realizadas"

    id = db.Column(db.Integer, primary_key=True)
    turma_id = db.Column(db.Integer, db.ForeignKey("turmas.id"), nullable=False)
    data = db.Column(db.Date, nullable=False, default=date.today)