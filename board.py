# Gestion de la grille

# Initialisation de la grille
def create_grille(lines, columns):
    grille = []

    for i in range(lines):
        nouvelle_ligne = []
        for j in range(columns):
            nouvelle_ligne.append(" ")
        grille.append(nouvelle_ligne)

    return grille


# Affichage de la grille
def display_grille(grille):
    nb_colonnes = len(grille[0])
    for row in grille:
        print("| " + " | ".join(row) + " |")
        print("+" + "---+" * nb_colonnes)

    indices = [str(i) for i in range(nb_colonnes)]
    print("  " + "   ".join(indices))