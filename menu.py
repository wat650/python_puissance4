from game import *
from utils import *


# Menu principal
def menu_principal(p):
    continuer = True

    while continuer:
        clear_console()
        print("\n" + "#" * 56)
        print("Menu principale\n".upper().center(56))
        print(f"Score : {p['score']} | Grille : {p['lignes']}x{p['colonnes']}".center(56))
        print("#" * 56 + "\n")

        print("1- Nouvelle partie")
        print("2- Modifier les paramètres")
        print("3- Changer d'utilisateur")
        print("4- Quitter \n")

        choix = get_secure_int("Que voulez-vous faire ? : ")

        match choix:
            case 1:
                print("Lancement de la partie...")
                pause()
                clear_console()
                playerToPlayer(p)
            case 2:
                print("Ouverture des paramètres...")
                pause()
            case 3:
                print("Déconnexion...")
                continuer = False
            case 4:
                print("Merci d'avoir joué ! À bientôt.")
                exit()
            case _:
                print("Choix invalide ! Veuillez choisir un nombre entre 1 et 4.")
                pause()


