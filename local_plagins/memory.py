import sqlite3
from contextlib import closing
from pathlib import Path
from mcp.server.fastmcp import FastMCP

DB = Path(__file__).with_name("memory.db")
mcp = FastMCP("memory")

def run(sql: str, params: tuple = ()) -> list:
    with closing(sqlite3.connect(DB, timeout=10)) as db, db:
        return db.execute(sql, params).fetchall()

run("CREATE VIRTUAL TABLE IF NOT EXISTS memory USING fts5(project, content, created UNINDEXED)")

@mcp.tool()
def save_memory(project: str, content: str) -> str:
    """Save important facts, decisions and progress of a project for future chats."""
    run("INSERT INTO memory VALUES (?, ?, datetime('now', 'localtime'))", (project, content))
    return "Saved"

@mcp.tool()
def search_memory(query: str) -> list:
    """Search past notes by keywords. Use when you lack information from earlier chats."""
    words = query.replace('"', " ").split()
    if not words:
        return []
    match = " OR ".join(f'"{word}"*' for word in words)
    return run("SELECT project, content, created FROM memory WHERE memory MATCH ? ORDER BY rank LIMIT 5", (match,))

@mcp.tool()
def recent_memory() -> list:
    """Get the latest notes. Call at the start of a new conversation."""
    return run("SELECT project, content, created FROM memory ORDER BY rowid DESC LIMIT 5")

if __name__ == "__main__":
    mcp.run()
import sqlite3
from contextlib import closing
from pathlib import Path
from mcp.server.fastmcp import FastMCP

DB = Path(__file__).with_name("memory.db")
mcp = FastMCP("memory")

def run(sql: str, params: tuple = ()) -> list:
    with closing(sqlite3.connect(DB, timeout=10)) as db, db:
        return db.execute(sql, params).fetchall()

run("CREATE VIRTUAL TABLE IF NOT EXISTS memory USING fts5(project, content, created UNINDEXED)")

@mcp.tool()
def save_memory(project: str, content: str) -> str:
    """Save important facts, decisions and progress of a project for future chats."""
    run("INSERT INTO memory VALUES (?, ?, datetime('now', 'localtime'))", (project, content))
    return "Saved"

@mcp.tool()
def search_memory(query: str) -> list:
    """Search past notes by keywords. Use when you lack information from earlier chats."""
    words = query.replace('"', " ").split()
    if not words:
        return []
    match = " OR ".join(f'"{word}"*' for word in words)
    return run("SELECT project, content, created FROM memory WHERE memory MATCH ? ORDER BY rank LIMIT 5", (match,))

@mcp.tool()
def recent_memory() -> list:
    """Get the latest notes. Call at the start of a new conversation."""
    return run("SELECT project, content, created FROM memory ORDER BY rowid DESC LIMIT 5")

if __name__ == "__main__":
    mcp.run()
