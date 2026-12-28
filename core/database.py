from pathlib import Path
import aiosqlite

DB_PATH = Path(__file__).resolve().parents[1] / "data" / "shadow.db"

async def initialize_database() -> None:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("PRAGMA foreign_keys=ON")
        await db.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            discord_id INTEGER PRIMARY KEY,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS nodes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            address TEXT NOT NULL,
            enabled INTEGER NOT NULL DEFAULT 1,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS vps (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            owner_id INTEGER NOT NULL,
            node_id INTEGER,
            container_name TEXT NOT NULL UNIQUE,
            os_image TEXT NOT NULL,
            ram_mb INTEGER NOT NULL,
            cpu INTEGER NOT NULL,
            disk_gb INTEGER NOT NULL,
            status TEXT NOT NULL DEFAULT 'unknown',
            expires_at TEXT,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(node_id) REFERENCES nodes(id)
        );
        CREATE TABLE IF NOT EXISTS installation_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            installer TEXT NOT NULL,
            target TEXT,
            status TEXT NOT NULL,
            details TEXT,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS backups (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            vps_id INTEGER NOT NULL,
            backup_name TEXT NOT NULL,
            path TEXT NOT NULL,
            status TEXT NOT NULL,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(vps_id) REFERENCES vps(id)
        );
        """)
        await db.commit()
