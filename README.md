![Python](https://img.shields.io/badge/python-3.12-blue) ![Docker](https://img.shields.io/badge/docker-ready-green) ![Aiogram](https://img.shields.io/badge/aiogram-3.x-blue)

---

## Project Overview

Is a Telegram bot built with **Python** and **Aiogram 3**.  
It uses **PostgreSQL**, **Redis**, and supports database migrations, user messaging, and admin features.  

Admin functionality includes post creation, user messaging, and managing interactive flows.

---

## Technology Stack

- Python 3.12  
- Aiogram 3.x  
- PostgreSQL (asyncpg + SQLAlchemy)  
- Redis  
- Docker + Docker Compose  
- Alembic for migrations

---

## Features

- Multi-step interactive messages  
- Photo and video sending  
- Navigation buttons and inline buttons  
- Admin panel: post creation and user broadcasting  
- Automatic cleanup of old data (configured with `CLEANUP_DAYS` and `CLEANUP_INTERVAL`)  

---

## Project Structure

```text
bot/
├─ handlers/          # command and callback handlers
├─ middlewares/       # middlewares, e.g., DB
├─ repositories/      # database repositories
├─ migrations/        # alembic migrations
├─ media/             # images and videos
├─ main.py            # entrypoint
├─ config.py          # configuration


````markdown
# Telegram Bot Installation Guide

---

## Local Setup

### Clone the repository:

```bash
git clone https://github.com/yourusername/zeratcool_project.git
cd zeratcool_project
````

### Create a virtual environment:

```bash
python -m venv venv
source venv/bin/activate  # Linux / Mac
venv\Scripts\activate     # Windows
```

### Install dependencies:

```bash
pip install -r requirements.txt
```

### Create a `.env` file:

```env
BOT_TOKEN=<your_token>
user_id=<your_telegram_id>
POSTGRES_DSN=postgresql+asyncpg://trade_user:12345678@localhost:5432/zerat_bot
REDIS_DSN=redis://127.0.0.1:6379/0
CLEANUP_DAYS=30
CLEANUP_INTERVAL=86400
```

### Run database migrations:

```bash
alembic upgrade head
```

### Start the bot:

```bash
python -m bot.main
```

---

## Docker Setup

1. Create `.env.docker` (similar to `.env`, but for containers).
2. Build and run with **docker-compose**:

```bash
docker-compose up --build
```

> The bot waits for the `migrator` container to finish before starting, ensuring safe initialization from scratch.

---

## Database Migrations

Managed using **Alembic**:

### Create a new migration:

```bash
alembic revision --autogenerate -m "Add new table"
```

### Apply migrations:

```bash
alembic upgrade head
```

### Rollback migration:

```bash
alembic downgrade -1
```

> In Docker, migrations are executed via a separate `migrator` container that runs before the bot container.

---

## Admin Features

* Create posts through commands
* Broadcast messages to all users
* View user statistics
* Manage interactive message steps

> Admin commands are restricted via `user_id` in `.env`

---

## Configuration

All settings are stored in `.env` or `.env.docker`:

| Variable           | Description                  |
| ------------------ | ---------------------------- |
| `BOT_TOKEN`        | Bot token                    |
| `user_id`          | Admin Telegram ID            |
| `POSTGRES_DSN`     | PostgreSQL connection string |
| `REDIS_DSN`        | Redis connection string      |
| `CLEANUP_DAYS`     | How many days to keep data   |
| `CLEANUP_INTERVAL` | Cleanup interval in seconds  |

---

## Useful Commands

* Run tests (pytest):

```bash
pytest
```

* Build Docker image:

```bash
docker-compose build
```

* Start containers:

```bash
docker-compose up
```

* Stop containers:

```bash
docker-compose down
```

---

## License

MIT License


