from controllers.tournament_controller import add_tournament, list_tournaments, add_players_to_tournament, create_round

def tournament_menu():
    while True:
        print("\n--- Gestion des tournois ---")
        print("1. Afficher la liste des tournois")
        print("2. Créer un nouveau tournoi")
        print("3. Ajouter des joueurs à un tournoi")
        print("4. Créer un round pour un tournoi")
        print("5. Retour au menu principal")
        choix = input("Votre choix : ")

        if choix == "1":
            list_tournaments()
        elif choix == "2":
            add_tournament()
        elif choix == "3":
            add_players_to_tournament()
        elif choix == "4":
            create_round()
        elif choix == "5":
            break
        else:
            print("Choix invalide, recommence.")