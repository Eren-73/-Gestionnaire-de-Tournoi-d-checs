# Gère la sauvegarde et le chargement des joueurs et tournois avec TinyDB
# Permet de persister l'état du programme entre deux utilisations
# RELEVANT FILES: models/player.py, models/tournament.py, controllers/player_controller.py

from tinydb import TinyDB
from models.player import Player
from models.tournament import Tournament

DB_PATH = "db.json"

def save_players(players):
    db = TinyDB(DB_PATH)
    table = db.table("players")
    table.truncate()
    table.insert_multiple([p.to_dict() for p in players])

def load_players():
    db = TinyDB(DB_PATH)
    table = db.table("players")
    return [Player.from_dict(d) for d in table.all()]

def save_tournaments(tournaments):
    db = TinyDB(DB_PATH)
    table = db.table("tournaments")
    table.truncate()
    table.insert_multiple([t.to_dict() for t in tournaments])

def load_tournaments():
    db = TinyDB(DB_PATH)
    table = db.table("tournaments")
    return [Tournament.from_dict(d) for d in table.all()]