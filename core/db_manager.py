import aiosqlite
import asyncio
from datetime import datetime, timezone

async def create_table():
    async with aiosqlite.connect("data/soundscrape.db") as db_obj:
        await db_obj.execute("""
                             CREATE TABLE IF NOT EXISTS download_history(
                                song_id TEXT PRIMARY KEY, 
                                status TEXT, 
                                created_at DATETIME, 
                                updated_at DATETIME
                             )
                            """)
        await db_obj.commit()

async def update_sing_status(song_id: str, status: str):
    now = datetime.now(timezone.utc).isoformat()
    async with aiosqlite.connect("data/soundscrape.db") as db:
        await db.execute("""
                        INSERT INTO download_history(song_id, status, created_at, update_at)
                        VALUES (?, ?, ?, ?)
                        ON CONFLICT(song_id) DO UPDATE SET
                            status = excluded.status,
                            updated_at = excluded.updated_at
                        """, (song_id, status, now, now))
        await db.commit()