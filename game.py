from board import *
from utils import pause, clear_console


def validation_coup(grille, coup):
    nbre_colonnes = len(grille[0])

    # Vérifier si la colonne est dans la grille
    if coup not in range(nbre_colonnes):
        print("Erreur : Cette colonne n'existe pas.")
        return False

    if grille[0][coup] != " ":
        print("Erreur : La colonne est pleine.")
        return False

    return True


def gravity(grille, coup, symbole):
    nbre_lignes = len(grille)

    for ligne in range(nbre_lignes - 1, -1, -1):
        if grille[ligne][coup] == " ":
            grille[ligne][coup] = symbole
            return ligne
    return -1


def verifier_victoire(grille, coup, num_ligne):
    symbole = grille[num_ligne][coup]
    nb_lignes = len(grille)
    nb_colonnes = len(grille[0])

    # 1. Gain VERTICAL
    if num_ligne <= nb_lignes - 4:
        if (grille[num_ligne + 1][coup] == symbole and
                grille[num_ligne + 2][coup] == symbole and
                grille[num_ligne + 3][coup] == symbole):
            return True

    # 2. Gain HORIZONTAL (Gauche + Droite)
    compteur_h = 1
    # Vers la gauche
    temp_c = coup - 1
    while temp_c >= 0 and grille[num_ligne][temp_c] == symbole:
        compteur_h += 1
        temp_c -= 1
    # Vers la droite
    temp_c = coup + 1
    while temp_c < nb_colonnes and grille[num_ligne][temp_c] == symbole:
        compteur_h += 1
        temp_c += 1

    if compteur_h >= 4: return True

    # 3. Gain DIAGONAL (Type: Haut-Gauche vers Bas-Droite)
    compteur_d1 = 1
    # Vers le haut-gauche
    tl, tc = num_ligne - 1, coup - 1
    while tl >= 0 and tc >= 0 and grille[tl][tc] == symbole:
        compteur_d1 += 1
        tl -= 1
        tc -= 1

    # Vers le bas-droite
    tl, tc = num_ligne + 1, coup + 1
    while tl < nb_lignes and tc < nb_colonnes and grille[tl][tc] == symbole:
        compteur_d1 += 1
        tl += 1
        tc += 1

    if compteur_d1 >= 4: return True

    # 4. Gain DIAGONAL (Type: Bas-Gauche vers Haut-Droite)
    compteur_d2 = 1
    # Vers le bas-gauche
    tl, tc = num_ligne + 1, coup - 1
    while tl < nb_lignes and tc >= 0 and grille[tl][tc] == symbole:
        compteur_d2 += 1
        tl += 1
        tc -= 1

    # Vers le haut-droite
    tl, tc = num_ligne - 1, coup + 1
    while tl >= 0 and tc < nb_colonnes and grille[tl][tc] == symbole:
        compteur_d2 += 1
        tl -= 1
        tc += 1

    if compteur_d2 >= 4: return True

    return False


def match_nul(grille):

    for case in grille[0]:
        if case == " ":
            return False

    return True


def playerToPlayer(p):

    nom_adversaire = input("Entrez le pseudo de votre adversaire : ").strip()
    while not nom_adversaire.isalnum() or len(nom_adversaire) == 0:
        print("Pseudo invalide !")
        nom_adversaire = input("Entrez le pseudo de votre adversaire : ").strip()

    grille = create_grille(p["lignes"], p["colonnes"])
    tour_joueur_1 = True

    while True:
        clear_console()
        display_grille(grille)

        pseudo_actuel = p["pseudo"] if tour_joueur_1 else nom_adversaire
        pion_actuel = p["pion_joueur"] if tour_joueur_1 else p["pion_adversaire"]

        print(f"\n--- Tour de {pseudo_actuel} ({pion_actuel}) ---")


        saisie = input(f"Colonne (0-{p['colonnes'] - 1}) ou 'q' pour quitter : ").lower().strip()

        if saisie == 'q':
            print("Partie interrompue.")
            break

        if not saisie.isdigit():
            print("Erreur : Entrez un nombre ou 'q'.")
            pause()
            continue

        colonne = int(saisie)


        if validation_coup(grille, colonne):
            ligne = gravity(grille, colonne, pion_actuel)

            if verifier_victoire(grille, colonne, ligne):
                clear_console()
                display_grille(grille)
                print(f"\nFELICITATIONS ! {pseudo_actuel} a gagné !")

                if tour_joueur_1:
                    p["score"] += 1
                    print(f"Nouveau score pour {p['pseudo']} : {p['score']}")

                pause()
                break

            if match_nul(grille):
                clear_console()
                display_grille(grille)
                print("\nMatch nul ! La grille est pleine.")
                pause()
                break

            tour_joueur_1 = not tour_joueur_1
        else:
            pause()


