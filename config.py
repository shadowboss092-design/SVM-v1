from __future__ import annotations
import json, os, stat, getpass
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CONFIG_PATH = ROOT / "config.json"
DEFAULTS = {"command_prefix": "1", "admin_id": 0, "vps_user_role_id": 0, "discord_token": ""}

def _write_secure(data: dict) -> None:
    tmp = CONFIG_PATH.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(data, indent=2), encoding="utf-8")
    os.chmod(tmp, stat.S_IRUSR | stat.S_IWUSR)
    tmp.replace(CONFIG_PATH)
    os.chmod(CONFIG_PATH, stat.S_IRUSR | stat.S_IWUSR)

def load_config() -> dict:
    if not CONFIG_PATH.exists():
        return {}
    try:
        data = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RuntimeError("config.json is unreadable or invalid; run python bot.py --setup") from exc
    for key in DEFAULTS:
        if key not in data:
            raise RuntimeError(f"Missing configuration key: {key}; run python bot.py --setup")
    return data

def setup_config() -> dict:
    print("\n" + "=" * 40 + "\n       PROXYNODES SHADOW VPS\n          INITIAL SETUP\n" + "=" * 40)
    token = getpass.getpass("Enter Discord bot token: ").strip()
    if not token:
        raise ValueError("Discord bot token cannot be empty.")
    admin = input("Enter Discord Admin User ID: ").strip()
    role = input("Enter VPS User Role ID: ").strip()
    prefix = input("Command prefix [1]: ").strip() or "1"
    if not admin.isdigit() or not role.isdigit():
        raise ValueError("Discord user and role IDs must be numeric.")
    if len(prefix) > 5 or any(ch.isspace() for ch in prefix):
        raise ValueError("Prefix must be 1-5 non-space characters.")
    data = {"discord_token": token, "admin_id": int(admin), "vps_user_role_id": int(role), "command_prefix": prefix}
    _write_secure(data)
    print("\n[OK] Configuration saved securely (config.json, mode 600).")
    return data

def ensure_config() -> dict:
    if not CONFIG_PATH.exists():
        return setup_config()
    return load_config()
