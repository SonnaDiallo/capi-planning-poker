# Rapport des tests complémentaires — Planning Poker

- **Projet :** CAPI Planning Poker
- **Groupe :** B3-3
- **Date :** Décembre 2026

## 1. Objectif

Cette campagne de tests complémentaires vise à vérifier le fonctionnement des modules de sauvegarde, de chargement et d'exportation des estimations.

Les scénarios ont été exécutés à l'aide d'un script Python indépendant utilisant les fonctions publiques du projet.

## 2. Résultats des tests

| ID | Scénario | Résultat | Observation |
|---|---|---|---|
| TM-01 | Sauvegarde et reprise d'une partie | Réussi | Les informations principales de la partie sont retrouvées après rechargement. |
| TM-02 | Chargement d'un fichier JSON invalide | Réussi | L'exception `ErreurSauvegarde` est correctement déclenchée. |
| TM-03 | Export des estimations | Réussi | Le fichier JSON est créé et les estimations attendues sont retrouvées. |

## 3. Détails des vérifications

### TM-01 — Sauvegarde et reprise

Une partie contenant un projet, deux joueurs, deux fonctionnalités et leurs estimations a été sauvegardée puis rechargée.

Les vérifications ont porté sur le nom du projet, les pseudos, les estimations, l'index de progression et le nombre de fonctionnalités.

**Résultat : réussi.**

### TM-02 — Fichier JSON invalide

Un fichier contenant un contenu JSON mal formé a été fourni à la fonction `charger_partie()`.

Le chargement a correctement déclenché l'exception `ErreurSauvegarde`.

**Résultat : réussi.**

### TM-03 — Export des estimations

Deux fonctionnalités avec des estimations respectives de 5 et 8 ont été exportées dans un fichier JSON.

Le projet et les valeurs des estimations ont été vérifiés après lecture du fichier.

**Résultat : réussi.**

## 4. Bilan

Les trois scénarios complémentaires ont été exécutés avec succès.

Cette campagne confirme le fonctionnement des principales opérations de sauvegarde, de reprise et d'exportation testées.

Elle complète les tests automatisés existants et apporte une vérification supplémentaire des modules de persistance et d'export.