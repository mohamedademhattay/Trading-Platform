# Marketplace d'agents de trading (PAMM)

Prototype full-stack qui permet de comparer des agents de trading : rendement mensuel, taux de réussite, perte maximale, encours, commission.

## Fonctionnalités

- API REST asynchrone : liste des agents, fiche d'un agent, données de marché.
- Interface Angular : tableau de bord et fiche détaillée de chaque agent.
- Données d'exemple chargées par un script.

## Technologies

| Partie | Outils |
|---|---|
| Backend | Python, FastAPI, SQLAlchemy (async), asyncpg |
| Base de données | PostgreSQL 15 |
| Frontend | Angular 16, TypeScript |
| Environnement | Docker Compose |

## Lancer le projet

```bash
docker compose up --build
```

Puis, dans un autre terminal, charger les données d'exemple :

```bash
docker compose exec backend python -m app.db.seed
```

- Interface : http://localhost:4200
- Documentation de l'API : http://localhost:8000/docs

## Structure

- `backend/` : API FastAPI, modèles, accès à la base
- `frontend/` : application Angular
- `docs/ARCHITECTURE.md` : architecture actuelle et évolutions possibles

## Limites

- L'interface affiche des données d'exemple intégrées au code : elle n'est pas encore reliée à l'API.
- Les prix de marché sont simulés.
- La page de connexion est une maquette : l'authentification n'est pas encore développée.
- L'investissement réel et l'allocation du capital ne sont pas gérés.
- Redis est déclaré dans Docker Compose, mais n'est pas encore utilisé.
