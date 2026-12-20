# Revue croisée du projet CAPI Planning Poker

- **Groupe :** B3-3
- **Membres :** Yasmine et Mathys
- **Date :** Décembre 2026

## 1. Objectif de la revue

La revue croisée a pour objectif de vérifier la qualité du projet Planning Poker, la cohérence de son organisation et le respect des fonctionnalités attendues.

Elle permet également d'identifier les points positifs et les éléments qui pourraient être améliorés.

## 2. Éléments examinés

Les éléments suivants ont été pris en compte lors de la revue :

- L'organisation du code en modules (`core`, `persistence` et `ui`).
- La séparation entre les règles métier, la gestion des données et l'interface utilisateur.
- La présence de tests automatisés avec `pytest`.
- La gestion du projet avec Git et GitHub.
- Le fonctionnement de l'intégration continue avec GitHub Actions.
- La documentation des décisions techniques et métier.

## 3. Points positifs relevés

- L'architecture modulaire facilite la lecture et la maintenance du code.
- Les règles métier sont regroupées dans un module dédié.
- Les tests automatisés permettent de vérifier plusieurs comportements importants du moteur de règles.
- L'intégration continue permet de détecter rapidement certaines régressions.
- Les décisions techniques et métier sont documentées dans les ADR.

## 4. Remarques et améliorations

Quelques améliorations peuvent encore être envisagées :

- Ajouter des tests automatisés pour les cas particuliers du moteur de règles, notamment le choix isolé de Café et une liste de votes vide.
- Compléter la documentation afin de faciliter la prise en main du projet.
- Vérifier régulièrement la correspondance entre les critères d'acceptation et les tests associés.
- Améliorer progressivement la couverture des tests sur les modules de persistance et d'interface.

## 5. Conclusion

La revue croisée met en évidence une organisation cohérente du projet et plusieurs bonnes pratiques de développement, notamment la modularité, les tests automatisés et l'intégration continue.

Elle permet également d'identifier des pistes d'amélioration pour renforcer la fiabilité du Planning Poker et faciliter sa maintenance.