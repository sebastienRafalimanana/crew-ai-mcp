from fastmcp import FastMCP
from typing import Optional
from . import db

mcp = FastMCP("postgres-client-server")

@mcp.tool()
async def list_database_tables() -> str:
    """Liste les tables disponibles dans la base de données pour comprendre la structure."""
    tables = await db.list_tables()
    return f"Tables found: {', '.join(tables)}"

@mcp.tool()
async def describe_table_schema(table_name: str) -> str:
    """Obtient le schéma (colonnes) d'une table spécifique."""
    try:
        columns = await db.describe_table(table_name)
        if not columns:
            return f"Table '{table_name}' not found or empty schema."
        
        schema_desc = f"Schema for table '{table_name}':\n"
        for col in columns:
            schema_desc += f"- {col['column_name']} ({col['data_type']}) [Nullable: {col['is_nullable']}]\n"
        return schema_desc
    except Exception as e:
        return f"Error describing table: {str(e)}"

@mcp.tool()
async def execute_sql_query(query: str) -> str:
    """
    Exécute une requête SQL SELECT arbitraire.
    Utilisez cet outil pour explorer les données quand le schéma est connu.
    INTERDIT: UPDATE, DELETE, DROP, INSERT.
    """
    query_upper = query.upper().strip()
    if not query_upper.startswith("SELECT"):
        return "Error: Only SELECT queries are allowed for safety."
        
    try:
        results = await db.execute_query(query)
        if not results:
            return "Query returned no results."
        return str(results)
    except Exception as e:
        return f"Database error: {str(e)}"

@mcp.tool()
async def find_client_generic(table_name: str, search_column: str, search_term: str) -> str:
    """
    Recherche générique dans une table de clients.
    Utile une fois que vous avez identifié la table et la colonne des clients.
    """
    query = f"SELECT * FROM {table_name} WHERE {search_column} ILIKE $1 LIMIT 10"
    try:
        results = await db.execute_query(query, f"%{search_term}%")
        return str(results)
    except Exception as e:
        return f"Error searching client: {str(e)}"

# Lifecycle management
# FastMCP gère le cycle de vie, mais on initialise la DB au premier appel via le dependency injection ou lazy loading dans db.py

# if __name__ == "__main__":
#     mcp.run()

if __name__ == "__main__":
    mcp.run(transport="http", host="127.0.0.1", port=8000)

