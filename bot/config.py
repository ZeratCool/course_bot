from dataclasses import dataclass
import os
from dotenv import load_dotenv

from bot.services.cleanup import cleanup_loop

@dataclass(frozen=True)
class Config:
    bot_token: str
    admin_id: int
    pg_dsn: str
    redis_dsn: str
    cleanup_days:int
    cleanup_interval:int

def load_config() -> Config:
    load_dotenv()
    bot_token = os.getenv("BOT_TOKEN")
    admin_id = int(os.getenv("USER_ID") or os.getenv("user_id"))

    pg_dsn = os.getenv("POSTGRES_DSN")
    redis_dsn = os.getenv("REDIS_DSN", "redis://redis:6379/0")

    cleanup_days = int(os.getenv("CLEANUP_DAYS"))
    cleanup_interval = int(os.getenv("CLEANUP_INTERVAL"))

    if not bot_token:
        raise RuntimeError("BOT_TOKEN is not set")
    if not admin_id:
        raise RuntimeError("USER_ID (admin) is not set")
    if not pg_dsn:
        raise RuntimeError("POSTGRES_DSN is not set")
    if not cleanup_days:
        raise RuntimeError("CLEANUP_DAYS is not set")
    if not cleanup_interval:
        raise RuntimeError("CLEANUP_INTERVAL is not set")

    return Config(
        bot_token=bot_token,
        admin_id=int(admin_id),
        pg_dsn=pg_dsn,
        redis_dsn=redis_dsn,
        cleanup_days=cleanup_days,
        cleanup_interval=cleanup_interval,
    )
