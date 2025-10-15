# Modèle de données pour un joueur d'échecs
# Permet de manipuler les joueurs dans tout le programme
# RELEVANT FILES: models/tournament.py, controllers/player_controller.py, controllers/persistence.py

class Player:
    def __init__(self, last_name, first_name, birth_date, gender, ranking):
        self.last_name = last_name
        self.first_name = first_name
        self.birth_date = birth_date
        self.gender = gender
        self.ranking = ranking

    def to_dict(self):
        return {
            "last_name": self.last_name,
            "first_name": self.first_name,
            "birth_date": self.birth_date,
            "gender": self.gender,
            "ranking": self.ranking
        }

    @classmethod
    
    def from_dict(cls, data):
        # Accepte camelCase ou snake_case pour compatibilité ascendante
        last_name = data.get("last_name", data.get("lastName", ""))
        first_name = data.get("first_name", data.get("firstName", ""))
        birth_date = data.get("birth_date", data.get("birthDate", ""))
        gender = data.get("gender", "")
        ranking = data.get("ranking", 0)
        return cls(last_name, first_name, birth_date, gender, ranking)