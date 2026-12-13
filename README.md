# DevInsights

A personal DevOps analytics platform on Azure. It scrapes GitHub activity,
streams it through a Kafka-compatible broker, lands it in a medallion data
warehouse, scores it for anomalies, and surfaces compliance insight through a
dashboard, LLM-generated reports, and a natural-language Q&A layer.

It mirrors the kind of DevSecOps analytics pipeline run in industry, built
local-first and deployed to Azure as a scheduled batch job with zero stored
credentials.

## Architecture

```mermaid
flowchart TD
    GH[GitHub REST API] -->|scrape| P[Producer]
    P -->|Kafka protocol| EH[Azure Event Hubs]
    EH --> C[Consumer]
    C -->|raw JSONL| BL[Azure Blob Storage]
    BL --> L[Loader]
    L -->|raw table| SQL[(Azure SQL)]
    SQL --> DBT[dbt medallion: bronze / silver / gold]
    DBT --> SQL
    SQL --> ML[Isolation Forest anomaly detection]
    ML -->|anomaly scores| SQL
    SQL --> DASH[Streamlit dashboard]
    SQL --> RPT[LLM compliance reports - Claude]
    RPT -->|embed| VS[(ChromaDB vector store)]
    SQL --> RAG[Ask DataInsights - RAG]
    VS --> RAG
```

The whole pipeline runs as a single scheduled **Azure Container Apps Job**
(daily cron). A **user-assigned managed identity** pulls every secret from Key
Vault at runtime, so no credentials live in code or images.

## Tech stack

- **Ingestion:** Python producer/consumer over Azure Event Hubs (Kafka protocol)
- **Storage:** Azure Blob (raw JSONL), Azure SQL (medallion warehouse)
- **Transform:** dbt (dbt-sqlserver) — bronze / silver / gold
- **ML:** scikit-learn Isolation Forest (unsupervised anomaly detection)
- **App:** Streamlit dashboard, Claude-generated reports, RAG Q&A
- **RAG:** sentence-transformers (local embeddings) + ChromaDB
- **Infra:** Terraform, Container Apps, managed identity, Key Vault
- **Tooling:** uv, mypy (strict), ruff, pre-commit, GitHub Actions CI

## Project structure

```
scrapers/      GitHub scraper + Kafka producer
consumer/      Kafka consumer + blob sink
loader/        Blob -> Azure SQL loader
transform/     dbt runner + models (medallion)
ml/            anomaly model train + predict
streamlit_app/ dashboard, reports, Ask DataInsights (RAG)
pipeline/      orchestration script + Dockerfile
terraform/     all Azure infrastructure
k8s/           reference Kubernetes manifests (not deployed)
docs/adr/      architecture decision records
```

## Local development

Requires Python 3.12 and uv.

```bash
uv sync
source set_env.sh          # loads secrets into the environment
make check                 # mypy --strict + ruff
PYTHONPATH=. uv run streamlit run streamlit_app/app.py
```

The pipeline can be run end-to-end locally with `pipeline/run_pipeline.sh`.

## Deployment

```bash
cd terraform
terraform init
terraform plan
terraform apply
```

This provisions the resource group, Event Hubs (Standard), Blob, Azure SQL,
Key Vault, ACR, the managed identity and role assignments, Log Analytics, and
the Container Apps Job.

### Cost control

The deployed footprint runs roughly €22–26/month, dominated by Event Hubs
Standard tier. The environment is torn down when not in active use:

```bash
terraform destroy
```

## Ask DataInsights (RAG)

A natural-language Q&A page over compliance report history. Past reports are
chunked, embedded locally (sentence-transformers) and stored in ChromaDB; a
question retrieves the relevant history, combines it with current gold-layer
facts, and Claude answers — grounded, with source citations and a query audit
log. Embedding is local, so report text never leaves the machine; only the
final prompt reaches Claude.

## Documentation

Key design decisions are recorded as ADRs in [`docs/adr/`](docs/adr/).
Reference Kubernetes manifests mirroring the Container Apps Job are in
[`k8s/`](k8s/).
