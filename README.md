# Gestionnaire de Tournoi d'Échecs

---

## 📚 Contexte du projet

Ce projet est une application console Python pour gérer des tournois d’échecs en mode hors-ligne.  
Il a été conçu pour remplacer une application en ligne peu fiable, et permettre aux organisateurs de gérer facilement :
- la création de tournois
- l’ajout de joueurs
- la gestion des rounds et des résultats
- la sauvegarde et le chargement des données localement

Le code est organisé selon le modèle MVC (Modèle-Vue-Contrôleur) pour rester propre, modulaire et facile à maintenir.  
La persistance des données se fait via TinyDB, une base de données légère au format JSON.

---

## ✨ Fonctionnalités principales

- **Gestion des joueurs**  
  - Ajouter un joueur (nom, prénom, date de naissance, sexe, classement)
  - Lister tous les joueurs

- **Gestion des tournois**  
  - Créer un tournoi (nom, lieu, dates, nombre de tours, contrôle du temps, description)
  - Lister tous les tournois
  - Ajouter des joueurs à un tournoi existant
  - Créer des rounds pour un tournoi

- **Gestion des rounds**  
  - Créer un round pour un tournoi sélectionné
  - (À compléter : génération suisse, saisie des résultats, classement)

- **Sauvegarde et chargement automatique**  
  - Toutes les données sont sauvegardées dans un fichier local (`db.json`) grâce à TinyDB

- **Interface console simple**  
  - Menus clairs pour naviguer entre les fonctionnalités

---

## 🚀 Comment installer et lancer le projet

1. **Cloner le dépôt et se placer dans le dossier du projet**

2. **Créer un environnement virtuel Python**
   ```
   python -m venv venv
   ```

3. **Activer l’environnement virtuel**
   - Sur Windows :
     ```
     venv\Scripts\activate
     ```
   - Sur Mac/Linux :
     ```
     source venv/bin/activate
     ```

4. **Installer les dépendances**
   ```
   pip install -r requirements.txt
   ```

5. **Lancer l’application**
   ```
   python -m views.main
   ```

---

## 🛠 Structure du projet

- `models/` : classes de données (joueur, tournoi, round, match)
- `controllers/` : logique métier, gestion de la persistance, gestion des entités
- `views/` : menus et affichage console
- `db.json` : fichier de sauvegarde des données (TinyDB)
- `requirements.txt` : dépendances Python
- `README.md` : ce fichier

---

## 🕹️ Comment utiliser le projet et les menus

### Menu principal

Quand tu lances le programme, tu arrives sur ce menu :

```
Bienvenue dans le gestionnaire de tournoi d'échecs !
1. Gérer les joueurs
2. Gérer les tournois
3. Quitter
Votre choix :
```

- Tape `1` pour accéder à la gestion des joueurs
- Tape `2` pour accéder à la gestion des tournois
- Tape `3` pour quitter l’application

---

### Menu "Gérer les joueurs"

```
--- Gestion des joueurs ---
1. Afficher la liste des joueurs
2. Ajouter un joueur
3. Retour au menu principal
Votre choix :
```

- `1` : Affiche tous les joueurs enregistrés
- `2` : Permet d’ajouter un nouveau joueur (nom, prénom, date de naissance, sexe, classement)
- `3` : Retour au menu principal

---

### Menu "Gérer les tournois"

```
--- Gestion des tournois ---
1. Afficher la liste des tournois
2. Créer un nouveau tournoi
3. Ajouter des joueurs à un tournoi
4. Créer un round pour un tournoi
5. Retour au menu principal
Votre choix :
```

- `1` : Affiche tous les tournois enregistrés
- `2` : Permet de créer un nouveau tournoi (nom, lieu, date, nombre de tours, contrôle du temps, description)
- `3` : Permet d’ajouter des joueurs existants à un tournoi sélectionné
- `4` : Permet de créer un round pour un tournoi sélectionné
- `5` : Retour au menu principal

---

## 📝 Notes complémentaires

- Toutes les données sont stockées localement dans `db.json`
- Le projet est conçu pour être simple, modulaire et facile à maintenir
- Tu peux étendre la logique pour ajouter la génération suisse, la saisie des résultats, et l’export de rapports

---

**N’hésite pas à lire le code source pour comprendre la structure et à l’adapter à tes besoins !**