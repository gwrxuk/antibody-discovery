# Biopharma Antibody Discovery Platform
# Uses conda for bioconda packages (ANARCI, AbNumber require HMMER)
FROM condaforge/mambaforge:24.1.2-2

USER root

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    curl \
    git \
    && rm -rf /var/lib/apt/lists/*

USER mambauser

# Install bioconda packages (abnumber includes ANARCI, HMMER)
RUN mamba install -y -n base -c conda-forge -c bioconda \
    python=3.11 \
    biopython \
    pandas \
    numpy \
    sqlalchemy \
    fastapi \
    "uvicorn[standard]" \
    jupyter \
    jupyterlab \
    abnumber \
    && mamba clean -a -y

# Set working directory
WORKDIR /app

# Copy requirements for pip-only packages
COPY requirements.txt ./

# Install additional pip packages
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY src/ ./src/
COPY notebooks/ ./notebooks/
COPY scripts/ ./scripts/

# Set Python path
ENV PYTHONPATH=/app/src
ENV PYTHONUNBUFFERED=1

# Expose ports: API (8000), Jupyter (8888)
EXPOSE 8000 8888

# Default: run API server
CMD ["uvicorn", "antibody_discovery.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
