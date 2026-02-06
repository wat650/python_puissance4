from board import *
from menu import *
from profil import *


def initialize_directory():
    if not os.path.exists('data'):
        os.makedirs('data')


if __name__ == '__main__':
    initialize_directory()

    p = profil_login_or_create()

    pause(message="Initialisation du programme, appuyez sur ENTREE...")
    menu_principal(p)



