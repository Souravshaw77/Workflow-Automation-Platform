# ⚡ FlowForge

> A Workflow Automation Platform inspired by **Zapier** and **n8n**, built using **Flask**, **MySQL**, **SQLAlchemy**, **JWT Authentication**, and **Docker**.

FlowForge is a backend-focused workflow automation platform that enables users to visually create, execute, and monitor automation workflows. Each workflow consists of multiple execution nodes such as **Manual Trigger**, **HTTP Request**, **Delay**, **Condition**, and **Email**, executed through a custom workflow engine.

The project follows a production-style layered architecture using **Repository-Service Pattern**, **Factory Pattern**, and **RESTful APIs**, making it modular, scalable, and easy to maintain.

---

# 🚀 Features

### 🔐 Authentication
- User Registration
- User Login
- JWT Authentication
- Refresh Token
- Protected APIs
- Logout

### 📊 Dashboard
- Total Workflows
- Total Executions
- Success Rate
- Running Executions
- Recent Workflows
- Recent Executions

### ⚙️ Workflow Management
- Create Workflow
- Update Workflow
- Delete Workflow
- Visual Workflow Builder
- Save Workflow Definition
- Execute Workflow

### ⚡ Workflow Engine
- Manual Trigger
- HTTP Request Node
- Delay Node
- Condition Node
- Email Node
- Sequential Workflow Execution
- Dynamic Node Execution using Factory Pattern

### 📜 Execution Monitoring
- Execution History
- Execution Details
- Node Execution Timeline
- Execution Logs
- Success / Failure Tracking

### 🐳 Docker Support
- Dockerized Flask Application
- Dockerized MySQL Database
- Docker Compose
- Persistent Database Volume

---

# 🛠 Tech Stack

## Backend
- Python 3.12
- Flask
- SQLAlchemy
- Flask-JWT-Extended
- Marshmallow
- Alembic

## Database
- MySQL 8

## Frontend
- HTML
- CSS
- Vanilla JavaScript

## DevOps
- Docker
- Docker Compose

## External APIs
- GitHub REST API
- Resend Email API

---

# 🏗 Architecture

```
                    Browser
                        │
                        ▼
              HTML + CSS + JavaScript
                        │
                        ▼
                Flask REST API
                        │
                        ▼
                 Service Layer
                        │
                        ▼
              Repository Layer
                        │
                        ▼
                 SQLAlchemy ORM
                        │
                        ▼
                     MySQL
```

---

# ⚙ Workflow Execution Flow

```
Workflow

      │

      ▼

Execution Service

      │

      ▼

Executor Factory

      │

 ┌────┼──────────────┐

 ▼    ▼              ▼

Manual Delay      HTTP Request

      │

      ▼

Condition

      │

      ▼

Email

      │

      ▼

Execution Logs

      │

      ▼

Execution History
```

---

# 📁 Project Structure

```
FlowForge/

│── app/
│   ├── api/
│   ├── executors/
│   ├── models/
│   ├── repositories/
│   ├── services/
│   ├── static/
│   ├── templates/
│   ├── utils/
│   ├── config.py
│   ├── extensions.py
│   └── __init__.py
│
├── migrations/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── run.py
└── README.md
```

---

# 💡 Design Patterns Used

- Repository Pattern
- Service Layer Pattern
- Factory Pattern
- Application Factory Pattern
- Layered Architecture

---

# 🗄 Database Design

Main Tables

- Users
- Organizations
- Organization Members
- Workflows
- Executions
- Execution Logs

Relationships

```
User
 │
 ├──────► Organization
 │
 └──────► Workflow
                │
                ▼
          Executions
                │
                ▼
         Execution Logs
```

---

# 🔄 Workflow Execution

Every workflow is stored as a JSON object.

Example

```json
{
    "nodes": [
        {
            "type": "manual"
        },
        {
            "type": "delay",
            "data": {
                "seconds": 5
            }
        },
        {
            "type": "http_request",
            "data": {
                "method": "GET",
                "url": "https://api.github.com/users/octocat"
            }
        }
    ]
}
```

During execution:

1. Workflow JSON is loaded.
2. Execution record is created.
3. Executor Factory selects the appropriate executor.
4. Every node is executed sequentially.
5. Execution logs are stored.
6. Workflow status is updated.

---

# 📡 REST APIs

## Authentication

| Method | Endpoint |
|---------|----------|
| POST | `/api/v1/auth/register` |
| POST | `/api/v1/auth/login` |
| POST | `/api/v1/auth/refresh` |
| GET | `/api/v1/auth/me` |
| POST | `/api/v1/auth/logout` |

---

## Workflows

| Method | Endpoint |
|---------|----------|
| POST | `/api/v1/workflows` |
| GET | `/api/v1/workflows` |
| GET | `/api/v1/workflows/<id>` |
| PATCH | `/api/v1/workflows/<id>` |
| DELETE | `/api/v1/workflows/<id>` |
| PUT | `/api/v1/workflows/<id>/definition` |

---

## Executions

| Method | Endpoint |
|---------|----------|
| POST | `/api/v1/executions/<workflow_id>/execute` |
| GET | `/api/v1/executions` |
| GET | `/api/v1/executions/<id>` |

---

## Dashboard

| Method | Endpoint |
|---------|----------|
| GET | `/api/v1/dashboard` |

---

# 🐳 Running with Docker

Clone the repository

```bash
git clone https://github.com/<username>/FlowForge.git

cd FlowForge
```

Build containers

```bash
docker compose up --build
```

Run database migrations

```bash
docker compose exec app flask db upgrade
```

Open

```
http://localhost:5000
```

---

# 💻 Local Setup

Create virtual environment

```bash
python -m venv venv
```

Activate

Mac/Linux

```bash
source venv/bin/activate
```

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run migrations

```bash
flask db upgrade
```

Start server

```bash
python run.py
```


# 📈 Future Enhancements

- Cron Scheduler
- Retry Mechanism
- Parallel Workflow Execution
- Redis Queue
- Celery Workers
- Slack Integration
- Webhook Trigger
- OpenAI Executor
- Workflow Versioning
- Real-time Execution Monitoring

---

# 📚 Key Learnings

Through this project I gained hands-on experience with:

- Building REST APIs using Flask
- JWT Authentication
- SQLAlchemy ORM
- MySQL Database Design
- Repository-Service Architecture
- Factory Design Pattern
- Workflow Execution Engines
- Docker Containerization
- Alembic Database Migrations
- External API Integration
- Production-style Backend Project Structure

---

# 👨‍💻 Author

**Sourav Shaw**

B.Tech CSE (Data Science)

Manipal Institute of Technology Bengaluru
---

## ⭐ If you found this project interesting, consider giving it a star.