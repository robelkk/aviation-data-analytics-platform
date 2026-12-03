# Proposed architecture

Status: design only; components are not yet implemented.

```mermaid
flowchart TD
 A[BTS historical flights] --> D[Python ingestion]
 B[Aircraft state API] --> D
 C[Aviation weather and airports] --> D
 D --> E[Bronze raw records]
 E --> F[Silver validated records]
 F --> G[Gold dimensional models]
 G --> H[SQL and BI analytics]
```

Start with a small reproducible batch pipeline before adding streaming and orchestration. Live aircraft observations and scheduled flight segments have distinct grains. Source licensing, quotas and hosting costs must be validated before deployment.
