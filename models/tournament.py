# Modèle de données pour un tournoi d'échecs
# Permet de gérer les informations et la structure d'un tournoi
# RELEVANT FILES: models/player.py, models/round.py, controllers/tournament_controller.py

class Tournament:
    def __init__(self, name, location, dates, rounds_count=4, time_control="blitz", description=""):
        self.name = name
        self.location = location
        self.dates = dates  # list of dates (strings)
        self.rounds_count = rounds_count
        self.rounds = []
        self.players = []
        self.time_control = time_control
        self.description = description

    def to_dict(self):
        return {
            "name": self.name,
            "location": self.location,
            "dates": self.dates,
            "rounds_count": self.rounds_count,
            "rounds": [r.to_dict() for r in self.rounds],
            "players": [p.to_dict() for p in self.players],
            "time_control": self.time_control,
            "description": self.description
        }

    @classmethod
    def from_dict(cls, data):
        from models.round import Round
        from models.player import Player
        t = cls(
            data["name"],
            data["location"],
            data["dates"],
            data.get("rounds_count", 4),
            data.get("time_control", "blitz"),
            data.get("description", "")
        )
        t.rounds = [Round.from_dict(r) for r in data.get("rounds", [])]
        t.players = [Player.from_dict(p) for p in data.get("players", [])]
        return t