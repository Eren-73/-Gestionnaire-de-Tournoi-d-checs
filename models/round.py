# Modèle de données pour un round de tournoi
# Permet de gérer les rounds et leurs matchs
# RELEVANT FILES: models/match.py, models/tournament.py, controllers/tournament_controller.py

class Round:
    def __init__(self, name, start_datetime, end_datetime=None):
        self.name = name
        self.start_datetime = start_datetime
        self.end_datetime = end_datetime
        self.matches = []

    def to_dict(self):
        return {
            "name": self.name,
            "startDateTime": self.start_datetime,  # camelCase pour compatibilité
            "endDateTime": self.end_datetime,
            "matches": [m.to_dict() for m in self.matches]
        }

    @classmethod
    def from_dict(cls, data):
        from models.match import Match
        # Accepte camelCase ou snake_case pour compatibilité ascendante
        start = data.get("start_datetime", data.get("startDateTime"))
        end = data.get("end_datetime", data.get("endDateTime"))
        r = cls(
            data["name"],
            start,
            end
        )
        r.matches = [Match.from_dict(m) for m in data.get("matches", [])]
        return r