import asyncpg
from contextlib import asynccontextmanager
from typing import List, Dict, Any, Optional
from mcp.server.fastmcp import Context

from .config import settings

_pool: Optional[asyncpg.Pool] = None

async def init_db():
    global _pool
    if _pool is None:
        _pool = await asyncpg.create_pool(dsn=settings.POSTGRES_DSN)

async def close_db():
    global _pool
    if _pool:
        await _pool.close()
        _pool = None

@asynccontextmanager
async def get_connection():
    if _pool is None:
        await init_db()
    async with _pool.acquire() as conn:
        yield conn

async def list_tables() -> List[str]:
    """Liste toutes les tables publiques de la base de données."""
    query = """
        SELECT table_name
        FROM information_schema.tables
        WHERE table_schema = 'public'
        ORDER BY table_name;
    """
    async with get_connection() as conn:
        rows = await conn.fetch(query)
        return [row['table_name'] for row in rows]

async def describe_table(table_name: str) -> List[Dict[str, str]]:
    """Récupère le schéma d'une table (colonnes et types)."""
    query = """
        SELECT column_name, data_type, is_nullable
        FROM information_schema.columns
        WHERE table_name = $1 AND table_schema = 'public'
        ORDER BY ordinal_position;
    """
    async with get_connection() as conn:
        rows = await conn.fetch(query, table_name)
        return [dict(row) for row in rows]

async def execute_query(query: str, *args) -> List[Dict[str, Any]]:
    """Exécute une requête SQL SELECT générique."""
    async with get_connection() as conn:
        rows = await conn.fetch(query, *args)
        return [dict(row) for row in rows]
