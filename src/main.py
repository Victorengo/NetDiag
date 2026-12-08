import platform

def main():
    print("=" * 40)
    print("          NETDIAG")
    print("=" * 40)
    print(f"Système : {platform.system()}")
    print(f"Version Python : {platform.python_version()}")
    print("Application démarrée avec succès !")

if __name__ == "__main__":
    main()
