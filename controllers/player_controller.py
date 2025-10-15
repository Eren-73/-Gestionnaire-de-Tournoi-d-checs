# Contrôleur pour la gestion des joueurs
# Permet d'ajouter, lister et sauvegarder les joueurs
# RELEVANT FILES: models/player.py, controllers/persistence.py, views/player_view.py

from models.player import Player
from controllers.persistence import save_players, load_players

def add_player():
    print("\nAjout d'un nouveau joueur :")
    last_name = input("Nom : ")
    first_name = input("Prénom : ")
    birth_date = input("Date de naissance (YYYY-MM-DD) : ")
    gender = input("Sexe (M/F) : ")
    ranking = int(input("Classement : "))
    player = Player(last_name, first_name, birth_date, gender, ranking)
    players = load_players()
    players.append(player)
    save_players(players)
    print("Joueur ajouté avec succès.")

def list_players():
    players = load_players()
    if not players:
        print("Aucun joueur enregistré.")
        return
    print("\nListe des joueurs :")
    for idx, p in enumerate(players, 1):
        print(f"{idx}. {p.last_name} {p.first_name} | Né(e) : {p.birth_date} | Sexe : {p.gender} | Classement : {p.ranking}")