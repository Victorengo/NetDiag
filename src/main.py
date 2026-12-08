from ping import ping_host

def main():
    while True:
        print("\n" + "=" * 40)
        print("              NETDIAG")
        print("=" * 40)
        print("1. Tester la connectivité réseau")
        print("2. Quitter")

        choice = input("\nVotre choix : ")

        if choice == "1":
            host = input("Entrez une adresse IP ou un nom de domaine : ")

            if not host.strip():
                print("Erreur : vous devez saisir une adresse.")
                continue

            print(f"\nDiagnostic de {host}...")
            success = ping_host(host.strip())

            if success:
                print("Résultat : machine joignable.")
            else:
                print("Résultat : échec du diagnostic.")

        elif choice == "2":
            print("Fermeture de NetDiag. À bientôt !")
            break

        else:
            print("Choix invalide. Sélectionnez 1 ou 2.")

if __name__ == "__main__":
    main()

