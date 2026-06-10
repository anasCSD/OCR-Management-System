from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Text
from sqlalchemy import DateTime

from datetime import datetime

from .db import Base


class OCRRecord(Base):

    __tablename__ = "ocr_records"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    image_name = Column(
        String(255),
        nullable=False
    )

    image_path = Column(
        String(500),
        nullable=False
    )

    ocr_json = Column(
        Text,
        nullable=False
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )