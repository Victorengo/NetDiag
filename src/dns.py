import socket


def resolve_dns(host):
    """Résout un nom de domaine en adresse IPv4."""

    try:
        ip_address = socket.gethostbyname(host)
        return ip_address

    except socket.gaierror:
        print(f"Erreur : impossible de résoudre le nom de domaine '{host}'.")
        return None
