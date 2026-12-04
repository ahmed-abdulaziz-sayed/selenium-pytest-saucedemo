"""Test configuration. Everything comes from environment variables (optionally a local .env file)."""

from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    base_url: str
    headless: bool
    timeout: int
    user: str
    locked_user: str
    password: str


def load_settings() -> Settings:
    return Settings(
        base_url=os.getenv("BASE_URL", "https://www.saucedemo.com"),
        headless=os.getenv("HEADLESS", "1") == "1",
        timeout=int(os.getenv("TIMEOUT", "10")),
        user=os.getenv("SHOP_USER", "standard_user"),
        locked_user=os.getenv("SHOP_LOCKED_USER", "locked_out_user"),
        # The demo site publishes this password on its own login page. It is kept in .env, not in the code.
        password=os.getenv("SHOP_PASSWORD", ""),
    )
