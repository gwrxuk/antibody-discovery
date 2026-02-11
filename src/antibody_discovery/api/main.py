"""
FastAPI application for antibody discovery, optimization, and library access.
"""

from typing import Optional

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="Antibody Discovery Platform",
    description="Biopharma antibody discovery, optimization, and proprietary library management",
    version="0.1.0",
)


class AnalyzeRequest(BaseModel):
    sequence: str
    chain_id: str = "H"
    scheme: str = "imgt"


class ExtractCDRsRequest(BaseModel):
    heavy_chain: str
    light_chain: str
    scheme: str = "imgt"


class HumanizeRequest(BaseModel):
    sequence: str
    chain_type: str = "H"
    scheme: str = "imgt"


class AddAntibodyRequest(BaseModel):
    name: str
    heavy_chain: str
    light_chain: str
    target: Optional[str] = None
    library_version: Optional[str] = None
    affinity_kd_nm: Optional[float] = None
    notes: Optional[str] = None


@app.get("/health")
def health():
    """Health check endpoint."""
    return {"status": "ok", "service": "antibody-discovery"}


@app.post("/discovery/analyze")
def analyze_sequence(req: AnalyzeRequest):
    """Analyze an antibody chain sequence and extract CDRs."""
    from antibody_discovery.discovery import analyze_antibody

    result = analyze_antibody(req.sequence, req.chain_id, req.scheme)
    return {
        "valid": result.valid,
        "chain_type": result.chain_type,
        "cdr1": result.cdr1_seq,
        "cdr2": result.cdr2_seq,
        "cdr3": result.cdr3_seq,
    }


@app.post("/discovery/extract-cdrs")
def extract_cdrs_endpoint(req: ExtractCDRsRequest):
    """Extract CDR regions from heavy and light chain pair."""
    from antibody_discovery.discovery import extract_cdrs

    return extract_cdrs(req.heavy_chain, req.light_chain, req.scheme)


@app.post("/optimization/humanize")
def humanize(req: HumanizeRequest):
    """Humanize an antibody chain via CDR grafting."""
    from antibody_discovery.optimization import humanize_chain

    result = humanize_chain(req.sequence, req.chain_type, req.scheme)
    if result is None:
        raise HTTPException(status_code=400, detail="Humanization failed")
    return {"humanized_sequence": result}


@app.post("/library/add")
def add_antibody(req: AddAntibodyRequest):
    """Add an antibody to the proprietary library."""
    from antibody_discovery.library import LibraryManager

    mgr = LibraryManager()
    entry = mgr.add(
        name=req.name,
        heavy_chain=req.heavy_chain,
        light_chain=req.light_chain,
        target=req.target,
        library_version=req.library_version,
        affinity_kd_nm=req.affinity_kd_nm,
        notes=req.notes,
    )
    return {"id": entry.id, "name": entry.name}


@app.get("/library/list")
def list_antibodies(
    target: Optional[str] = None,
    library_version: Optional[str] = None,
    limit: int = 100,
):
    """List antibodies in the library with optional filters."""
    from antibody_discovery.library import LibraryManager

    mgr = LibraryManager()
    entries = mgr.list(target=target, library_version=library_version, limit=limit)
    return [
        {
            "id": e.id,
            "name": e.name,
            "target": e.target,
            "library_version": e.library_version,
        }
        for e in entries
    ]
