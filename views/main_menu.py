# Menu principal du programme console
# Affiche les options principales et gère la navigation utilisateur
# RELEVANT FILES: views/main.py, controllers/player_controller.py, controllers/tournament_controller.py

from views.player_view import player_menu
from views.tournament_view import tournament_menu

def main_menu():
    while True:
        print("\nBienvenue dans le gestionnaire de tournoi d'échecs !")
        print("1. Gérer les joueurs")
        print("2. Gérer les tournois")
        print("3. Quitter")
        choix = input("Votre choix : ")

        if choix == "1":
            player_menu()
        elif choix == "2":
            tournament_menu()
        elif choix == "3":
            print("Au revoir !")
            break
        else:
            print("Choix invalide, recommence.")