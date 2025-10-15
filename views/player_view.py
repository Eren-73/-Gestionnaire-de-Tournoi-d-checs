# Sous-menu pour la gestion des joueurs
# Permet d'afficher et de gérer les actions liées aux joueurs
# RELEVANT FILES: views/main_menu.py, controllers/player_controller.py, controllers/persistence.py

from controllers.player_controller import add_player, list_players

def player_menu():
    while True:
        print("\n--- Gestion des joueurs ---")
        print("1. Afficher la liste des joueurs")
        print("2. Ajouter un joueur")
        print("3. Retour au menu principal")
        choix = input("Votre choix : ")

        if choix == "1":
            list_players()
        elif choix == "2":
            add_player()
        elif choix == "3":
            break
        else:
            print("Choix invalide, recommence.")