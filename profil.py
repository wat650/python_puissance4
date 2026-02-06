import json
import os

from utils import get_secure_int


def welcome_message(pseudo, chemin):
    if os.path.exists(chemin):
        message = f"BON RETOUR IN PUISSANCE 4 {pseudo.upper()}"
    else:
        message = f"WELCOME IN PUISSANCE 4 {pseudo.upper()}"

    print("============================================================")
    print("++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")
    print("+                                                          +")
    print(f"|{message.center(58)}|")
    print("+                                                          +")
    print("++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")
    print("============================================================\n")




def profil_login_or_create():
    pseudo = input("Entrer votre pseudo: ").strip() # Efface l'espace a la fin de la chaine

    while not pseudo.isalnum() or len(pseudo) == 0:
        print("Pseudo invalide (lettres et chiffres uniquement) !")
        pseudo = input("Entrer votre pseudo: ").strip()

    pseudo = pseudo.lower()
    chemin = f"data/{pseudo}.json"

    if os.path.exists(chemin):
        welcome_message(pseudo, chemin)
        with open(chemin, "r") as f:
            profil = json.load(f)
    else:
        welcome_message(pseudo, chemin)
        profil = {
            "pseudo": pseudo,
            "lignes": 6,
            "colonnes": 7,
            "pion_joueur": "X",
            "pion_adversaire": "O",
            "score": 0
        }
        # On sauvegarde le nouveau profil
        with open(chemin, "w") as f:
            json.dump(profil, f, indent=4)

    return profil


def changer_pions(profil):
    pions = ["X", "O", "★", "♥", "●", "♦", "♣", "♠", "💔", "❣", "✿", "✪", "☯", "✡", "❄", "☀", "💣", "🔥"]

    # Choix du pion du joueur
    print("\n--- PERSONNALISATION DES PIONS ---")
    for i, pion in enumerate(pions):  # enumerate donne l'index et l'objet en même temps
        print(f"     {i} = {pion}")

    while True:
        choix1 = get_secure_int("Quel pion voulez-vous utiliser ? ")
        if 0 <= choix1 < len(pions):
            profil["pion_joueur"] = pions[choix1]
            break
        print("Index invalide, réessayez.")

    # Choix du pion de l'adversaire
    print(f"\nPion joueur sélectionné : {profil['pion_joueur']}")
    print("Choisissez maintenant le pion de l'adversaire (doit être différent) :")

    while True:
        choix2 = get_secure_int("Quel pion pour l'adversaire ? ")
        if 0 <= choix2 < len(pions):
            if pions[choix2] != profil["pion_joueur"]:
                profil["pion_adversaire"] = pions[choix2]
                break
            else:
                print("Erreur : L'adversaire ne peut pas avoir le même pion que vous !")
        else:
            print("Index invalide, réessayez.")

    print(f"\nConfiguration réussie : {profil['pion_joueur']} vs {profil['pion_adversaire']}")


