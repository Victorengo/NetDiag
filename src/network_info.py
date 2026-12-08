import json
import socket
import subprocess
import ipaddress


def get_network_info():
    """Récupère les informations des interfaces réseau actives."""

    computer_name = socket.gethostname()

    command = (
        "Get-NetIPConfiguration | "
        "Where-Object { $_.NetAdapter.Status -eq 'Up' } | "
        "ForEach-Object { "
        "[PSCustomObject]@{ "
        "Interface = $_.InterfaceAlias; "
        "IPv4 = @($_.IPv4Address | ForEach-Object { $_.IPAddress }); "
        "PrefixLength = @($_.IPv4Address | ForEach-Object { $_.PrefixLength }); "
        "Gateway = @($_.IPv4DefaultGateway | ForEach-Object { $_.NextHop }); "
        "Status = $_.NetAdapter.Status "
        "} "
        "} | ConvertTo-Json -Depth 4 -Compress"
    )

    try:
        result = subprocess.run(
            ["powershell.exe", "-NoProfile", "-Command", command],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=15
        )

        if result.returncode != 0:
            print("Erreur lors de la récupération des informations réseau.")
            return None

        if not result.stdout.strip():
            print("Aucune interface réseau active trouvée.")
            return None

        configurations = json.loads(result.stdout)

        if isinstance(configurations, dict):
            configurations = [configurations]

        interfaces = []

        for config in configurations:
            addresses = config.get("IPv4", [])
            prefixes = config.get("PrefixLength", [])
            gateways = config.get("Gateway", [])

            if isinstance(addresses, str):
                addresses = [addresses]

            if isinstance(prefixes, int):
                prefixes = [prefixes]

            if isinstance(gateways, str):
                gateways = [gateways]

            subnet_masks = [
                str(ipaddress.IPv4Network(f"0.0.0.0/{prefix}").netmask)
                for prefix in prefixes
            ]

            interfaces.append({
                "interface": config.get("Interface"),
                "ipv4": addresses,
                "masque": subnet_masks,
                "passerelle": gateways,
                "etat": config.get("Status")
            })

        return {
            "ordinateur": computer_name,
            "interfaces": interfaces
        }

    except subprocess.TimeoutExpired:
        print("Erreur : délai d'attente dépassé.")
        return None

    except (json.JSONDecodeError, OSError, ValueError) as error:
        print(f"Erreur technique : {error}")
        return None
