"""
Zoho OAuth 2.0 helper.

Usage:
    from zoho_auth import get_session

    session = get_session()
    resp = session.get("https://mail.zoho.com/api/accounts")
    print(resp.json())

The module reads credentials from environment variables (or a .env file) and
exchanges the stored refresh token for a short-lived access token automatically.
Tokens are cached in memory for the lifetime of the process; call
get_access_token(force_refresh=True) to force a new exchange.
"""

from __future__ import annotations

import os
import time
import json
import stat
import threading
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv()

_lock = threading.Lock()

# In-memory token cache: {"access_token": str, "expires_at": float}
_cache: dict = {}

# Optional on-disk token file so the token survives between process restarts.
# Set ZOHO_TOKEN_FILE env var to a path, e.g. ".tokens/zoho.json"
_TOKEN_FILE = Path(os.getenv("ZOHO_TOKEN_FILE", ".tokens/zoho.json"))


def _accounts_url(path: str) -> str:
    domain = os.environ.get("ZOHO_ACCOUNTS_DOMAIN", "zoho.com")
    return f"https://accounts.{domain}/oauth/v2/{path}"


def _load_token_from_disk() -> dict | None:
    try:
        if _TOKEN_FILE.exists():
            data = json.loads(_TOKEN_FILE.read_text())
            if data.get("expires_at", 0) > time.time() + 30:
                return data
    except Exception:
        pass
    return None


def _save_token_to_disk(data: dict) -> None:
    try:
        _TOKEN_FILE.parent.mkdir(parents=True, exist_ok=True)
        tmp = _TOKEN_FILE.with_suffix(".tmp")
        tmp.write_text(json.dumps(data))
        tmp.rename(_TOKEN_FILE)
        # Owner-read/write only — keeps the access token off group/world perms.
        _TOKEN_FILE.chmod(stat.S_IRUSR | stat.S_IWUSR)
    except Exception:
        pass  # disk persistence is best-effort


def _fetch_new_token() -> dict:
    """Exchange the refresh token for a new access token."""
    client_id = os.environ["ZOHO_CLIENT_ID"]
    client_secret = os.environ["ZOHO_CLIENT_SECRET"]
    refresh_token = os.environ["ZOHO_REFRESH_TOKEN"]

    resp = requests.post(
        _accounts_url("token"),
        params={
            "grant_type": "refresh_token",
            "client_id": client_id,
            "client_secret": client_secret,
            "refresh_token": refresh_token,
        },
        timeout=15,
    )
    resp.raise_for_status()
    body = resp.json()

    if "access_token" not in body:
        raise RuntimeError(f"Token exchange failed: {body}")

    expires_in = int(body.get("expires_in", 3600))
    data = {
        "access_token": body["access_token"],
        "expires_at": time.time() + expires_in,
    }
    return data


def get_access_token(force_refresh: bool = False) -> str:
    """Return a valid access token, refreshing if necessary."""
    with _lock:
        global _cache

        if not force_refresh:
            # Check in-memory cache first (fastest)
            if _cache.get("expires_at", 0) > time.time() + 30:
                return _cache["access_token"]

            # Fall back to disk cache
            disk = _load_token_from_disk()
            if disk:
                _cache = disk
                return _cache["access_token"]

        # Fetch a new token from Zoho
        _cache = _fetch_new_token()
        _save_token_to_disk(_cache)
        return _cache["access_token"]


def get_session() -> requests.Session:
    """Return a requests.Session pre-configured with a valid Bearer token."""
    token = get_access_token()
    session = requests.Session()
    session.headers.update(
        {
            "Authorization": f"Zoho-oauthtoken {token}",
            "Content-Type": "application/json",
        }
    )
    return session
