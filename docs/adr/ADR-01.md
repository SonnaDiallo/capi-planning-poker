# ADR-01 — Choix de Python et Tkinter

- **Statut :** Accepté
- **Projet :** CAPI Planning Poker
- **Groupe :** B3-3
- **Date :** Décembre 2026

## 1. Contexte

Dans le cadre du projet CAPI Planning Poker, nous devons développer une application permettant à plusieurs joueurs d'estimer collectivement les fonctionnalités d'un projet selon les principes du Planning Poker.

L'application doit permettre de configurer une partie, d'importer un backlog, de réaliser des votes individuels masqués, de valider les estimations et de sauvegarder ou exporter les résultats.

Le projet nécessite un langage accessible, adapté à une architecture modulaire et permettant de proposer une interface utilisateur.

## 2. Décision

Nous avons retenu **Python** comme langage de programmation principal et **Tkinter** pour développer l'interface graphique.

Le projet repose sur une architecture organisée en trois couches :

- `src/core/` : gestion des modèles, des cartes, des règles de validation et du déroulement du jeu.
- `src/persistence/` : import du backlog, sauvegarde des parties et export des estimations.
- `src/ui/` : interfaces utilisateur, avec une version console (`console.py`) et une version graphique (`tk_app.py`).

Cette organisation permet de séparer la logique métier des interactions avec l'utilisateur et de la gestion des données.

## 3. Alternatives envisagées

### 3.1. Java

Java aurait permis de développer une application structurée et orientée objet. Cependant, Python a été retenu pour sa simplicité de mise en œuvre et sa rapidité de développement dans le contexte du projet.

### 3.2. Développement d'une interface web

Une interface web aurait permis d'accéder à l'application depuis un navigateur. Cette solution aurait toutefois nécessité la mise en place d'une architecture supplémentaire comprenant notamment un serveur et une interface front-end.

### 3.3. Autres bibliothèques graphiques Python

Des bibliothèques comme PyQt ou Kivy auraient également pu être utilisées. Tkinter a été retenu pour sa disponibilité avec Python et sa simplicité d'intégration.

## 4. Conséquences positives

- Développement rapide grâce à la simplicité de Python.
- Séparation claire entre logique métier, persistance et interface utilisateur.
- Possibilité de proposer deux interfaces : console et graphique.
- Utilisation de Tkinter sans dépendance graphique externe à installer.
- Facilité de création et d'exécution des tests automatisés avec pytest.
- Possibilité de générer la documentation technique avec pdoc.

## 5. Conséquences négatives et limites

- Tkinter propose des possibilités de personnalisation graphique plus limitées que certaines bibliothèques spécialisées.
- L'application nécessite un environnement Python compatible avec Tkinter.
- L'interface graphique reste une application de bureau et ne permet pas un accès direct depuis un navigateur.
- La version console et la version graphique nécessitent chacune une gestion de leurs interactions utilisateur.

## 6. Conclusion

Le choix de Python et Tkinter répond aux besoins du projet CAPI Planning Poker. Cette combinaison permet de développer une application modulaire, de proposer une interface console et une interface graphique, tout en conservant une architecture simple à maintenir et à tester.