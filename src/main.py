from ping import ping_host
from dns import resolve_dns
from network_info import get_network_info
from logger import log_diagnostic, log_error


def display_network_info():
    """Affiche les informations réseau de l'ordinateur."""

    info = get_network_info()

    if not info:
        log_error("INFO RÉSEAU | Échec de récupération des informations")
        return

    print("\n========== INFORMATIONS RÉSEAU ==========")
    print(f"Nom de l'ordinateur : {info['ordinateur']}")

    for interface in info["interfaces"]:
        print("\n----------------------------------------")
        print(f"Interface : {interface['interface']}")
        print(f"État : {interface['etat']}")

        print("Adresse(s) IPv4 :")
        for address in interface["ipv4"]:
            print(f"  - {address}")

        print("Masque(s) réseau :")
        for mask in interface["masque"]:
            print(f"  - {mask}")

        print("Passerelle(s) :")
        gateways = interface["passerelle"]

        if any(gateways):
            for gateway in gateways:
                if gateway:
                    print(f"  - {gateway}")
        else:
            print("  - Aucune passerelle configurée")

    print("\n========================================")

    log_diagnostic(
        f"INFO RÉSEAU | ordinateur={info['ordinateur']} "
        f"| interfaces={len(info['interfaces'])}"
    )


def main():
    while True:
        print("\n" + "=" * 40)
        print("              NETDIAG")
        print("=" * 40)
        print("1. Tester la connectivité réseau")
        print("2. Résoudre un nom de domaine (DNS)")
        print("3. Afficher les informations réseau locales")
        print("4. Quitter")

        choice = input("\nVotre choix : ")

        if choice == "1":
            host = input("Entrez une adresse IP ou un nom de domaine : ")

            if not host.strip():
                print("Erreur : vous devez saisir une adresse.")
                continue

            host = host.strip()
            print(f"\nDiagnostic de {host}...")
            success = ping_host(host)

            if success:
                print("Résultat : machine joignable.")
                log_diagnostic(f"PING | cible={host} | résultat=SUCCÈS")
            else:
                print("Résultat : échec du diagnostic.")
                log_error(f"PING | cible={host} | résultat=ÉCHEC")

        elif choice == "2":
            host = input("Entrez un nom de domaine : ")

            if not host.strip():
                print("Erreur : vous devez saisir un nom de domaine.")
                continue

            host = host.strip()
            print(f"\nRésolution DNS de {host}...")
            ip_address = resolve_dns(host)

            if ip_address:
                print(f"Adresse IPv4 : {ip_address}")
                log_diagnostic(f"DNS | domaine={host} | adresse={ip_address}")
            else:
                log_error(f"DNS | domaine={host} | résultat=ÉCHEC")

        elif choice == "3":
            display_network_info()

        elif choice == "4":
            print("Fermeture de NetDiag. À bientôt !")
            log_diagnostic("APPLICATION | Fermeture de NetDiag")
            break

        else:
            print("Choix invalide. Sélectionnez 1, 2, 3 ou 4.")


if __name__ == "__main__":
    main()
