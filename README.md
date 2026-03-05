# Class Tracker 📚

![Python](https://img.shields.io/badge/python-3.11-blue)
![Flask](https://img.shields.io/badge/framework-flask-black)
![Database](https://img.shields.io/badge/database-sqlite-green)
![Scheduler](https://img.shields.io/badge/automation-apscheduler-orange)

**Class Tracker** é um sistema de gerenciamento de turmas e aulas desenvolvido em Python com Flask.
Ele permite registrar turmas, confirmar aulas realizadas e gerar relatórios automáticos enviados para o Discord.

O projeto também possui um **scheduler automático**, que envia notificações diárias de aulas e um relatório semanal diretamente para um canal do Discord.

---

## 📸 Demonstração

![Discord Notification](https://i.imgur.com/Kx3AHaX.png)

---

## 🚀 Funcionalidades

* Cadastro de turmas
* Listagem de turmas cadastradas
* Registro de aulas realizadas
* Validação para evitar registrar aulas em dias incorretos
* Prevenção de duplicidade de aulas no mesmo dia
* Consulta de aulas programadas para o dia
* Relatório semanal de aulas
* Envio automático de mensagens no Discord
* Scheduler automático (APScheduler)

---

## 🛠 Tecnologias Utilizadas

* **Python**
* **Flask**
* **Flask-SQLAlchemy**
* **SQLite**
* **APScheduler**
* **Requests**
* **python-dotenv**
* **Discord Webhook**

---

## 📂 Estrutura do Projeto

```
class_tracker
│
├── app.py
├── scheduler.py
├── database.py
├── models.py
│
├── services
│   └── aula_service.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ⚙️ Instalação

Clone o repositório:

```bash
git clone https://github.com/seu-usuario/class_tracker.git
cd class_tracker
```

Crie um ambiente virtual:

```bash
python -m venv venv
```

Ative o ambiente virtual:

Windows

```bash
venv\Scripts\activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

---

## 🔑 Variáveis de Ambiente

Crie um arquivo `.env` na raiz do projeto.

Exemplo:

```
DISCORD_WEBHOOK=https://discord.com/api/webhooks/seu_webhook_aqui
```

Um exemplo também está disponível no arquivo:

```
.env.example
```

---

## ▶️ Executando o Projeto

Inicie o servidor Flask:

```bash
python app.py
```

O servidor estará disponível em:

```
http://127.0.0.1:5000
```

---

## ⏰ Automação

O sistema possui um **scheduler automático** que executa tarefas programadas:

* **Segunda a Sexta às 09:00** → envia as aulas do dia para o Discord
* **Domingo às 09:00** → envia um relatório semanal de aulas

---

## 📊 Exemplo de Mensagem no Discord

### Aulas do Dia

```
📚 Aulas de Hoje

Python Básico
Matéria: Programação
Horário: 14:00
```

### Relatório Semanal

```
📊 Relatório da Semana

Total de Turmas: 3
Aulas Previstas: 3
Aulas Realizadas: 2
Pendentes: 1
```

---

## 📌 Objetivo do Projeto

Este projeto foi desenvolvido como parte de uma atividade prática para demonstrar:

* criação de APIs com Flask
* uso de banco de dados com SQLAlchemy
* automação de tarefas com APScheduler
* integração com serviços externos (Discord)
* organização de código utilizando Service Layer

---

## 👩‍💻 Autor

Projeto desenvolvido por **Marianna Pedroso**.
