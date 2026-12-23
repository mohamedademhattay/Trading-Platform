# Architecture

## État actuel

```mermaid
flowchart LR
    A[Interface Angular 16] -.->|liaison à développer| B[API FastAPI]
    B -->|SQLAlchemy async| P[(PostgreSQL)]
    B --> M[Données de marché simulées]
```

- `api/` : routes HTTP (agents, données de marché)
- `services/` : logique métier
- `crud/` : accès aux données
- `models/` et `schemas/` : tables SQLAlchemy et schémas Pydantic

## Évolutions possibles (non développées)

1. Relier l'interface Angular à l'API.
2. Authentification JWT et rôles.
3. Données de marché réelles en temps réel (WebSocket).
4. Mise en cache avec Redis.
5. Allocation du capital des investisseurs et calcul des commissions.
6. Tests automatisés et intégration continue.
