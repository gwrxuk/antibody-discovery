"""
Proprietary antibody library database models and manager.

Stores heavy/light chain sequences, metadata, and library versions.
"""

import os
from datetime import datetime
from typing import Optional

from sqlalchemy import (
    Column,
    DateTime,
    Float,
    Integer,
    String,
    Text,
    create_engine,
)
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()


class AntibodyEntry(Base):
    """Antibody entry in the proprietary library."""

    __tablename__ = "antibody_entries"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255), nullable=False, index=True)
    heavy_chain = Column(Text, nullable=False)
    light_chain = Column(Text, nullable=False)
    target = Column(String(255))
    library_version = Column(String(50))
    affinity_kd_nm = Column(Float)
    notes = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class LibraryManager:
    """Manages proprietary antibody library CRUD operations."""

    def __init__(self, database_url: Optional[str] = None):
        url = database_url or os.getenv(
            "DATABASE_URL", "sqlite:///data/antibody_library.db"
        )
        if url.startswith("sqlite"):
            db_path = url.replace("sqlite:///", "")
            os.makedirs(os.path.dirname(db_path) or ".", exist_ok=True)
        self.engine = create_engine(url, echo=False)
        Base.metadata.create_all(self.engine)
        self.Session = sessionmaker(bind=self.engine)

    def add(
        self,
        name: str,
        heavy_chain: str,
        light_chain: str,
        target: Optional[str] = None,
        library_version: Optional[str] = None,
        affinity_kd_nm: Optional[float] = None,
        notes: Optional[str] = None,
    ) -> AntibodyEntry:
        """Add an antibody to the library."""
        session = self.Session()
        entry = AntibodyEntry(
            name=name,
            heavy_chain=heavy_chain,
            light_chain=light_chain,
            target=target,
            library_version=library_version,
            affinity_kd_nm=affinity_kd_nm,
            notes=notes,
        )
        session.add(entry)
        session.commit()
        session.refresh(entry)
        session.close()
        return entry

    def get(self, antibody_id: int) -> Optional[AntibodyEntry]:
        """Get an antibody by ID."""
        session = self.Session()
        entry = session.get(AntibodyEntry, antibody_id)
        session.close()
        return entry

    def list(
        self,
        target: Optional[str] = None,
        library_version: Optional[str] = None,
        limit: int = 100,
    ) -> list[AntibodyEntry]:
        """List antibodies with optional filters."""
        session = self.Session()
        q = session.query(AntibodyEntry)
        if target:
            q = q.filter(AntibodyEntry.target == target)
        if library_version:
            q = q.filter(AntibodyEntry.library_version == library_version)
        entries = q.order_by(AntibodyEntry.created_at.desc()).limit(limit).all()
        session.close()
        return entries
