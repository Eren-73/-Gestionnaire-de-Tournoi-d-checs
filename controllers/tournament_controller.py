# Contrôleur pour la gestion des tournois
# Permet d'ajouter, lister et sauvegarder les tournois
# RELEVANT FILES: models/tournament.py, controllers/persistence.py, views/tournament_view.py

from controllers.persistence import save_tournaments, load_tournaments, load_players
from models.tournament import Tournament
from controllers.persistence import save_tournaments, load_tournaments
from models.round import Round
from controllers.persistence import load_tournaments, save_tournaments, load_players

import datetime

def add_tournament():
    print("\nCréation d'un nouveau tournoi :")
    name = input("Nom du tournoi : ")
    location = input("Lieu : ")
    dates = [input("Date (YYYY-MM-DD) : ")]
    rounds_count = int(input("Nombre de tours (défaut 4) : ") or 4)
    time_control = input("Contrôle du temps (bullet/blitz/rapide) : ")
    description = input("Description : ")
    tournament = Tournament(name, location, dates, rounds_count, time_control, description)
    tournaments = load_tournaments()
    tournaments.append(tournament)
    save_tournaments(tournaments)
    print("Tournoi créé avec succès.")

def list_tournaments():
    tournaments = load_tournaments()
    if not tournaments:
        print("Aucun tournoi enregistré.")
        return
    print("\nListe des tournois :")
    for idx, t in enumerate(tournaments, 1):
        print(f"{idx}. {t.name} | Lieu : {t.location} | Dates : {', '.join(t.dates)} | Tours : {t.rounds_count} | Temps : {t.time_control}")



        # Contrôleur pour la gestion des tournois
        # Permet d'ajouter, lister et sauvegarder les tournois
        # RELEVANT FILES: models/tournament.py, controllers/persistence.py, views/tournament_view.py
        
        
def add_players_to_tournament():
        tournaments = load_tournaments()
        if not tournaments:
            print("Aucun tournoi disponible.")
            return
        print("\nSélectionnez un tournoi :")
        for idx, t in enumerate(tournaments, 1):
            print(f"{idx}. {t.name}")
        choix = input("Numéro du tournoi : ")
        try:
            tournoi = tournaments[int(choix)-1]
        except (ValueError, IndexError):
            print("Choix invalide.")
            return
    
        players = load_players()
        if not players:
            print("Aucun joueur disponible.")
            return
        print("\nJoueurs disponibles :")
        for idx, p in enumerate(players, 1):
            print(f"{idx}. {p.last_name} {p.first_name}")
        print("Entrez les numéros des joueurs à ajouter, séparés par des virgules (ex: 1,3,5) :")
        nums = input("Numéros : ").split(",")
        for n in nums:
            try:
                joueur = players[int(n.strip())-1]
                if joueur not in tournoi.players:
                    tournoi.players.append(joueur)
            except (ValueError, IndexError):
                print(f"Numéro invalide : {n}")
        save_tournaments(tournaments)
        print("Joueurs ajoutés au tournoi.")





def create_round():
    tournaments = load_tournaments()
    if not tournaments:
        print("Aucun tournoi disponible.")
        return
    print("\nSélectionnez un tournoi :")
    for idx, t in enumerate(tournaments, 1):
        print(f"{idx}. {t.name}")
    choix = input("Numéro du tournoi : ")
    try:
        tournoi = tournaments[int(choix)-1]
    except (ValueError, IndexError):
        print("Choix invalide.")
        return

    round_name = f"Round {len(tournoi.rounds)+1}"
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    new_round = Round(round_name, now)
    tournoi.rounds.append(new_round)
    save_tournaments(tournaments)
    print(f"{round_name} créé pour le tournoi {tournoi.name}.")