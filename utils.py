import os

# Clear screen
def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')


# Récuperation d'un entier
def get_secure_int(message="Entrez votre choix : "):
    while True:
        saisi = input(message)

        if saisi.isdigit():
            return int(saisi)
        else:
            print("Entrée invalide, veuillez réessayer !")


# Marquer un temps d'arret
def pause(message="Appuyez sur Entrée pour continuer..."):
    print("\n" + "-" * 60)
    input(message)
    print("-" * 60)