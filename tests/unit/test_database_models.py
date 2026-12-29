import uuid

from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from services.api.db.base import Base
from services.api.models import Document, ProcessingJob


def test_document_and_processing_job_relationship_round_trip():
    engine = create_engine(
        "sqlite+pysqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)

    with Session(engine) as session:
        document = Document(
            filename="contract.pdf",
            content_type="application/pdf",
            storage_key="documents/contract.pdf",
            file_size_bytes=2048,
            sha256_checksum="a" * 64,
        )
        document.processing_jobs.append(ProcessingJob(job_type="extract"))
        session.add(document)
        session.commit()
        assert isinstance(document.id, uuid.UUID)

        stored_document = session.get(Document, document.id)
        assert stored_document is not None
        assert stored_document.processing_jobs[0].job_type == "extract"
        assert stored_document.processing_jobs[0].document_id == document.id

    engine.dispose()
