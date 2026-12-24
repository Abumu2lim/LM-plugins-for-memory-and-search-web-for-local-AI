# AI MCP Servers

A collection of custom Model Context Protocol (MCP) servers built with Python. The project provides AI assistants with persistent memory and web search capabilities.

## Features

### 1. Memory Server
A persistent memory system powered by SQLite and FTS5.

- Save important facts, decisions and project progress.
- Search stored information using full-text search.
- Retrieve the latest saved memories.
- Persistent local database (`memory.db`).

**Available tools:**
- `save_memory(project, content)`
- `search_memory(query)`
- `recent_memory()`

### 2. Web Search Server
An MCP server that provides web search and webpage extraction.

- Search the internet using DuckDuckGo.
- Retrieve current local date and time.
- Fetch webpage content.
- Extract readable text from HTML pages using BeautifulSoup.

**Available tools:**
- `get_current_time()`
- `web_search(query)`
- `fetch_page(url)`

## Tech Stack

- Python
- Model Context Protocol (MCP)
- SQLite
- SQLite FTS5
- Requests
- BeautifulSoup4
- DuckDuckGo Search (`ddgs`)

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/AI-MCP-Servers.git
cd AI-MCP-Servers
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Servers

Start the memory server:

```bash
python memory_server.py
```

Start the web search server:

```bash
python search_server.py
```

Each server runs independently and exposes its tools through MCP.

## Database

The memory server automatically creates a local SQLite database named `memory.db`.

The database uses FTS5 (Full-Text Search) to provide keyword-based memory retrieval.

## Project Structure

```text
AI-MCP-Servers/
├── memory_server.py
├── search_server.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Future Improvements

- Semantic memory search using embeddings.
- Memory categorization and tagging.
- Improved search ranking.
- Support for additional MCP tools.
- Integration with local LLMs through LM Studio.

## License

MIT License.
