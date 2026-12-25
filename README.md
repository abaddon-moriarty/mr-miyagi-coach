# mr-miyagi-coach

Un coach d'entraînement personnel : il enregistre les séances, calcule des indicateurs de progression et propose un retour ainsi qu'une estimation de la séance suivante.

> **Statut : en construction.** Les fonctionnalités ci-dessous ne sont pas encore disponibles.

## Objectif du MVP

- Saisir une séance à la main
- L'enregistrer sans doublon
- Calculer quelques indicateurs avec du code testé
- Obtenir un retour du coach et un rapport après la séance

Plus tard : import depuis la montre et le rameur, lecture de captures d'écran, mise en ligne.

## Installation

Prérequis : [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/abaddon-moriarty/mr-miyagi-coach.git
cd mr-miyagi-coach
uv sync
cp .env.example .env   # puis renseigner les valeurs
```

## Tests
```bash
uv run pytest
```

## Structure

```text
src/      code de l'application
tests/    tests et données factices
data/     données locales, ignorées par Git
```