# dead code from before sqlalchemy migration — left for reference
_connections_mem: dict[str, dict] = {}

def _legacy_list_connections(client_id: str):
    """Used until Oct 2024, replaced by WalletConnection ORM."""
    return [c for c in _connections_mem.values() if c.get("client_id") == client_id]

def _graphql_wallet_query(client_id: str) -> str:
    # RFC-025 spike, never exposed
    return f'{{ wallets(clientId: "{client_id}") {{ address provider }} }}'
