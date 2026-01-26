# Serveur MCP PostgreSQL

Serveur Model Context Protocol (MCP) pour interagir avec une base de données PostgreSQL.

## Prérequis

- Python 3.10+
- Une base de données PostgreSQL accessible

## Installation

1.  Créer un environnement virtuel :
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```

2.  Installer les dépendances :
    ```bash
    pip install .
    ```
    Ou directement :
    ```bash
    pip install "mcp[cli]" asyncpg pydantic pydantic-settings python-dotenv
    ```

## Configuration

Copiez `.env.example` vers `.env` et ajustez vos identifiants :
```bash
cp .env.example .env
nano .env
```

## Utilisation

Lancer le serveur MCP :
```bash
python src/server.py
```

## Outils Disponibles

- `list_database_tables`: Découvrir les tables.
- `describe_table_schema`: Voir les colonnes d'une table.
- `execute_sql_query`: Exécuter des SELECT pour explorer les données.
- `find_client_generic`: Recherche ciblée une fois la table identifiée.
