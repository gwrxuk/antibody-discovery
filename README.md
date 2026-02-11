# Biopharma Antibody Discovery Platform

Docker-based platform for **antibody discovery**, **optimization**, and **proprietary library** management in biopharma R&D.

## Features

| Capability | Description |
|------------|-------------|
| **Discovery** | Sequence analysis, CDR identification (CDR1/2/3), numbering schemes (IMGT, Chothia, Kabat, AHo) |
| **Optimization** | Humanization via CDR grafting onto human germlines |
| **Proprietary Libraries** | SQLite-backed storage for antibody sequences, metadata, targets, and versions |

## Tech Stack

- **AbNumber** / **ANARCI** – antibody numbering and classification (bioconda)
- **Biopython** – sequence handling
- **FastAPI** – REST API
- **SQLAlchemy** – library database
- **Jupyter Lab** – interactive analysis

## Quick Start

### Build and run the API

```bash
docker compose build
docker compose up -d antibody-discovery
```

- **API**: http://localhost:8000  
- **Docs**: http://localhost:8000/docs  

### Run Jupyter Lab

```bash
docker compose --profile notebooks up -d jupyter
```

- **Jupyter Lab**: http://localhost:8889 (token in logs)

### CLI

```bash
# Analyze a chain
docker compose run antibody-discovery python scripts/run_discovery.py analyze "QVQLQQSGAELARPGASVKMSCKASGYTFTRYTMHWVKQRPGQGLEWIGYINPSRGYTNYNQKFKDKATLTTDKSSSTAYMQLSSLTSEDSAVYYCARYYDDHYCLDYWGQGTTLTVSS" --chain H

# Extract CDRs from H+L pair
docker compose run antibody-discovery python scripts/run_discovery.py extract-cdrs <heavy_seq> <light_seq>

# Humanize a chain
docker compose run antibody-discovery python scripts/run_discovery.py humanize <sequence> --chain H
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check |
| POST | `/discovery/analyze` | Analyze chain, return CDRs |
| POST | `/discovery/extract-cdrs` | Extract CDRs from heavy + light |
| POST | `/optimization/humanize` | Humanize chain (CDR grafting) |
| POST | `/library/add` | Add antibody to library |
| GET | `/library/list` | List library entries (with filters) |

## Project Structure

```
antibody-discovery/
├── Dockerfile              # Conda + bioconda (abnumber, ANARCI)
├── docker-compose.yml      # API + Jupyter services
├── requirements.txt        # pip-only packages
├── data/                   # SQLite DB (mounted volume)
├── notebooks/              # Jupyter notebooks
├── scripts/                # CLI tools
└── src/
    └── antibody_discovery/
        ├── discovery/      # Sequence analysis, CDR extraction
        ├── optimization/   # Humanization
        ├── library/        # Proprietary library DB
        └── api/            # FastAPI app
```

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `DATABASE_URL` | `sqlite:///app/data/antibody_library.db` | Library database URL |
| `PYTHONPATH` | `/app/src` | Python path for imports |

## Extending the Platform

- **Affinity maturation** – in-silico mutagenesis, scoring
- **Structure prediction** – AlphaFold2 / RosettaFold integration
- **Library screening** – virtual screening workflows
- **PostgreSQL** – replace SQLite for larger libraries

## License

MIT
