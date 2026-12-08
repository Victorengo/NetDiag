from ping import ping_host
from dns import resolve_dns


def main():
    while True:
        print("\n" + "=" * 40)
        print("              NETDIAG")
        print("=" * 40)
        print("1. Tester la connectivité réseau")
        print("2. Résoudre un nom de domaine (DNS)")
        print("3. Quitter")

        choice = input("\nVotre choix : ")

        if choice == "1":
            host = input("Entrez une adresse IP ou un nom de domaine : ")

            if not host.strip():
                print("Erreur : vous devez saisir une adresse.")
                continue

            print(f"\nDiagnostic de {host.strip()}...")
            success = ping_host(host.strip())

            if success:
                print("Résultat : machine joignable.")
            else:
                print("Résultat : échec du diagnostic.")

        elif choice == "2":
            host = input("Entrez un nom de domaine : ")

            if not host.strip():
                print("Erreur : vous devez saisir un nom de domaine.")
                continue

            print(f"\nRésolution DNS de {host.strip()}...")
            ip_address = resolve_dns(host.strip())

            if ip_address:
                print(f"Adresse IPv4 : {ip_address}")

        elif choice == "3":
            print("Fermeture de NetDiag. À bientôt !")
            break

        else:
            print("Choix invalide. Sélectionnez 1, 2 ou 3.")


if __name__ == "__main__":
    main()
