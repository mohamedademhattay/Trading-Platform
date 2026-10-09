# Trading Platform Architecture

## Objectif
Concevoir une plateforme de trading institutionnelle avec frontend Angular, backend Python FastAPI, données temps réel, gestion d'ordres, risques, algorithmes et observabilité.

## Choix d'architecture
- Frontend: Angular + TypeScript + Lightweight Charts
- Backend: FastAPI (Python) en services modulaires
- Temps réel: WebSocket natif + Redis Pub/Sub
- Stockage: PostgreSQL relationnel + TimescaleDB pour séries temporelles + Redis cache
- Message bus: Kafka (ordre) / RabbitMQ (optionnel selon le besoin)
- Auth: JWT + OAuth2 + TOTP
- Déploiement: Docker Compose pour développement, Kubernetes pour production
- Monitoring: Prometheus + Grafana + OpenTelemetry

## Diagramme d'architecture

```mermaid
flowchart TD
    subgraph UI[Frontend]
      A[Angular App]
      A -->|REST / WebSocket| B[API Gateway]
      A -->|WS Subscriptions| G[Realtime Service]
    end

    subgraph Backend
      B[API Gateway / Auth Service]
      C[Market Data Service]
      D[Order Management Service]
      E[Risk Management Service]
      F[Strategy / Algo Service]
      G[Realtime Service]
      H[Notification Service]
    end

    subgraph Data[Data Layer]
      P[PostgreSQL]
      T[TimescaleDB]
      R[Redis Cache]
      K[Kafka]
    end

    B -->|Auth / User API| P
    B -->|Order API| D
    B -->|Portfolio API| P
    B -->|Risk API| E
    C -->|Normalized ticks| T
    C -->|Publish market events| K
    D -->|Order events| K
    F -->|Strategy events| K
    E -->|Risk signals| K
    K -->|Broadcast| G
    G -->|WS / push| A
    H -->|Alerts| A
    H -->|Email/SMS/Telegram| External[External Channels]
    R -->|Cache| B
    R -->|Cache| D
    R -->|Cache| E
    R -->|Cache| F
    R -->|Cache| G
```

## Modules clés
1. Market Data Engine
   - Ingestion WebSocket tick/quote
   - Normalisation multi-exchange
   - Stockage OHLCV dans TimescaleDB
   - Historique + replay

2. Order Management System
   - Lifecycle d'ordres avancé
   - Audit trail et exécution
   - OCO, trailing stop, stop-limit

3. Risk Management
   - Contrôles de taille de position
   - Drawdown, VaR, P&L temps réel
   - Coupure automatique selon seuils

4. Algorithmic Trading
   - Stratégies visuelles + éditeur de code
   - Backtesting avec slippage/commission
   - Paper trading

5. PAMM Marketplace
   - Agents trader publics avec profil, risque et AUM
   - Choix d’agent, investissement proportionnel, commission performance
   - Simulateur de gain, projections et contrat de souscription

6. Dashboard
   - Tableaux de bord en temps réel
   - Graphiques de performance, corrélations, allocations

6. Auth & Sécurité
   - Roles: Admin / Trader / Read-Only / API User
   - Sécurisation endpoints + rate limiting
   - Journalisation et détection d’anomalies

7. Notifications
   - Alertes de prix, d’ordres, de risques
   - Envoi in-app, email, SMS, Telegram

## Principes d'architecture
- CQRS / event-driven pour flux d'ordres
- Séparation nette entre domaine et infrastructure
- Services stateless, scalables horizontalement
- Optimistic UI + confirmation WebSocket
- Déploiement blue/green ou canary
- Observabilité native: métriques, traces, logs structurés

## Prochaines étapes
1. Définir le schéma de base de données pour TimescaleDB + PostgreSQL
2. Spécifier les contrats API REST et WebSocket
3. Construire le module Market Data Engine
4. Mettre en place le skeleton FastAPI et l’application Angular

## Décisions immédiates
- On part sur Angular + FastAPI car tu as insisté sur Angular.
- On garde une architecture modulaire pour pouvoir migrer vers K8s.
- On commence par le moteur de données marché, puis l’OMS, puis le risque et enfin l’UI.
