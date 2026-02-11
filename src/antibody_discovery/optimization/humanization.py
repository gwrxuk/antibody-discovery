"""
Antibody humanization via CDR grafting onto human germlines.

Uses AbNumber's graft_cdrs_onto_human_germline() for in-silico humanization.
"""

from typing import Optional


def humanize_chain(
    sequence: str,
    chain_type: str = "H",
    scheme: str = "imgt",
) -> Optional[str]:
    """
    Humanize an antibody chain by grafting CDRs onto the nearest human germline.

    Args:
        sequence: Non-human (e.g., murine) antibody chain sequence
        chain_type: 'H' (heavy) or 'L' (light)
        scheme: Numbering scheme for alignment

    Returns:
        Humanized sequence, or None if grafting fails
    """
    from abnumber import Chain

    try:
        chain = Chain(sequence, scheme=scheme, id=chain_type)
        humanized = chain.graft_cdrs_onto_human_germline()
        return str(humanized) if humanized else None
    except Exception:
        return None
