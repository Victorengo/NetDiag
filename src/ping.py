import subprocess
import platform

def ping_host(host):
    """Teste la connectivité vers une machine."""
    if platform.system() == "Windows":
        command = ["ping", "-n", "4", host]
    else:
        command = ["ping", "-c", "4", host]

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            encoding="cp850",
            timeout=10
        )
        print(result.stdout)
        return result.returncode == 0

    except subprocess.TimeoutExpired:
        print("Erreur : délai d'attente dépassé.")
        return False

    except FileNotFoundError:
        print("Erreur : commande ping introuvable.")
        return False


