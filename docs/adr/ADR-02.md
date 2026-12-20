# ADR-02 — Décisions métier du moteur Planning Poker

- **Statut :** Accepté
- **Projet :** CAPI Planning Poker
- **Groupe :** B3-3
- **Date :** Décembre 2026

## 1. Contexte

Le moteur de règles du Planning Poker doit déterminer si les votes des joueurs permettent de valider une estimation ou si une nouvelle action est nécessaire.

Plusieurs situations particulières doivent être prises en compte : les votes différents, l'incertitude d'un joueur, la pause café, ainsi que le calcul de la médiane lorsque le nombre de votes est pair.

Afin de garantir un comportement cohérent, les décisions métier ont été formalisées dans la table de décision du livrable R2.

## 2. Décisions retenues

### 2.1. Unanimité au premier tour

Au premier tour, l'unanimité est obligatoire, quelle que soit la règle de validation configurée.

Si les joueurs ne choisissent pas tous la même valeur, un nouveau tour de vote est demandé.

### 2.2. Règle stricte

Avec la règle stricte, une estimation est validée uniquement lorsque tous les joueurs ont sélectionné la même valeur.

Si les votes sont différents, le moteur demande un nouveau vote.

### 2.3. Règle médiane

À partir du deuxième tour, lorsque les votes sont numériques et que l'unanimité n'est pas nécessaire, le moteur applique la règle médiane.

- Avec un nombre impair de votes, la valeur centrale après tri est retenue.
- Avec un nombre pair de votes, la convention retenue consiste à choisir la valeur centrale inférieure.

Par exemple, pour les votes `[3, 5, 8, 13]`, l'estimation retenue est `5`.

### 2.4. Vote incertain (`?`)

Lorsqu'au moins un joueur sélectionne la carte `?`, l'estimation ne peut pas être validée.

Le moteur déclenche une discussion entre les joueurs afin de clarifier les divergences avant de poursuivre le vote.

L'action renvoyée est `discussion`.

### 2.5. Pause café collective

Lorsque tous les joueurs sélectionnent la carte Café, la partie est mise en pause.

Aucune estimation n'est validée. L'action renvoyée par le moteur est `pause`.

### 2.6. Café sélectionné par un seul joueur

Lorsqu'un seul joueur sélectionne la carte Café, il ne s'agit pas d'une pause collective.

Le vote doit être repris et l'action renvoyée est `reprendre`.

### 2.7. Liste de votes vide

Lorsqu'aucun joueur n'a voté, aucune estimation ne peut être validée.

Le moteur demande un nouveau tour de vote et renvoie l'action `revote`.

## 3. Séparation entre valeurs de vote et actions

Les cartes utilisées par les joueurs et les actions renvoyées par le moteur ont des rôles différents.

Les cartes représentent les choix effectués pendant le vote : valeurs numériques, `?` ou Café.

Les actions indiquent le comportement que le moteur doit déclencher :

| Action | Signification |
|---|---|
| `valide` | L'estimation est validée. |
| `revote` | Un nouveau tour de vote est demandé. |
| `pause` | La partie est mise en pause. |
| `reprendre` | Le vote doit être repris après un choix isolé de Café. |
| `discussion` | Une discussion est demandée en cas d'incertitude. |

Cette distinction évite de confondre une carte sélectionnée par un joueur avec une décision du moteur.

## 4. Conséquences positives

- Les comportements du moteur sont définis de manière explicite.
- Les situations particulières sont prises en compte.
- Les règles de validation sont cohérentes entre les différents tours.
- Les actions possibles sont clairement identifiées.
- La table de décision R2 facilite la compréhension et la vérification des comportements attendus.

## 5. Limites et points restant à tester

Deux situations figurant dans la table de décision R2 ne disposent pas encore de tests automatisés spécifiques :

- Le choix de Café par un seul joueur, qui doit déclencher l'action `reprendre`.
- Une liste de votes vide, qui doit déclencher l'action `revote`.

Ces situations sont documentées dans R2, mais leur comportement doit encore être vérifié par des tests automatisés.

## 6. Conclusion

Les décisions retenues permettent de formaliser les comportements du moteur de règles du Planning Poker, notamment pour l'unanimité, la médiane, l'incertitude et la pause café.

Elles constituent une référence commune pour le développement, les tests et la maintenance du projet.