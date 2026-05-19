# Technical Architecture Blueprint — {{SYSTEM_NAME}}

## System Objective
{{OBJECTIVE}}

## Architecture Option A — MVP
```mermaid
flowchart LR
    User[User] --> App[Application]
    App --> DB[(Database)]
```

## Architecture Option B — Recommended Production
```mermaid
flowchart LR
    User[User] --> CDN[CDN / Hosting]
    CDN --> App[Frontend App]
    App --> Auth[Auth]
    App --> API[API Layer]
    API --> DB[(Database)]
    API --> Storage[(Storage)]
    API --> Logs[Logs / Monitoring]
```

## Architecture Option C — Enterprise / Scalable
```mermaid
flowchart LR
    User[User] --> WAF[WAF]
    WAF --> LB[Load Balancer]
    LB --> App[Frontend]
    App --> APIGW[API Gateway]
    APIGW --> Services[Service Layer]
    Services --> DB[(Primary DB)]
    Services --> Cache[(Cache)]
    Services --> Queue[Queue]
    Services --> ObjectStorage[(Object Storage)]
    Services --> Observability[Logs / Metrics / Traces]
```

## Component Responsibility Matrix

| Component | Responsibility | Owner | Failure Mode | Mitigation |
|---|---|---|---|---|
| {{COMPONENT}} | {{RESPONSIBILITY}} | {{OWNER}} | {{FAILURE}} | {{MITIGATION}} |
