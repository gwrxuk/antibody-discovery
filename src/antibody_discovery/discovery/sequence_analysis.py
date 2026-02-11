"""
Antibody sequence discovery and analysis using AbNumber/ANARCI.

Provides CDR identification, numbering schemes (IMGT, Chothia, Kabat),
and chain classification.
"""

from typing import Optional
from dataclasses import dataclass


@dataclass
class AntibodyAnalysis:
    """Result of antibody sequence analysis."""

    chain_type: str  # H (heavy) or L (light)
    scheme: str
    sequence: str
    cdr1_seq: Optional[str]
    cdr2_seq: Optional[str]
    cdr3_seq: Optional[str]
    framework_regions: dict
    valid: bool
    raw_chain: Optional[object] = None


def analyze_antibody(
    sequence: str,
    chain_id: str = "H",
    scheme: str = "imgt",
) -> AntibodyAnalysis:
    """
    Analyze an antibody chain sequence.

    Args:
        sequence: Amino acid sequence (single letter codes)
        chain_id: 'H' for heavy chain, 'L' for light chain
        scheme: Numbering scheme ('imgt', 'chothia', 'kabat', 'aho')

    Returns:
        AntibodyAnalysis with CDR regions and metadata
    """
    from abnumber import Chain

    try:
        chain = Chain(sequence, scheme=scheme, id=chain_id)
        return AntibodyAnalysis(
            chain_type=chain.chain_type or chain_id,
            scheme=scheme,
            sequence=str(chain),
            cdr1_seq=getattr(chain, "cdr1_seq", None),
            cdr2_seq=getattr(chain, "cdr2_seq", None),
            cdr3_seq=getattr(chain, "cdr3_seq", None),
            framework_regions=getattr(chain, "regions", {}),
            valid=True,
            raw_chain=chain,
        )
    except Exception:
        return AntibodyAnalysis(
            chain_type=chain_id,
            scheme=scheme,
            sequence=sequence,
            cdr1_seq=None,
            cdr2_seq=None,
            cdr3_seq=None,
            framework_regions={},
            valid=False,
            raw_chain=None,
        )


def extract_cdrs(heavy_seq: str, light_seq: str, scheme: str = "imgt") -> dict:
    """
    Extract CDR regions from heavy and light chain sequences.

    Returns:
        Dict with heavy/light CDR1, CDR2, CDR3 sequences
    """
    h_analysis = analyze_antibody(heavy_seq, "H", scheme)
    l_analysis = analyze_antibody(light_seq, "L", scheme)

    return {
        "heavy": {
            "cdr1": h_analysis.cdr1_seq,
            "cdr2": h_analysis.cdr2_seq,
            "cdr3": h_analysis.cdr3_seq,
        },
        "light": {
            "cdr1": l_analysis.cdr1_seq,
            "cdr2": l_analysis.cdr2_seq,
            "cdr3": l_analysis.cdr3_seq,
        },
        "valid": h_analysis.valid and l_analysis.valid,
    }
