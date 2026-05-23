from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from database import Base


class TODO(Base):
    __tablename__ = "TODOs"

    task_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    task_name = Column(String, nullable=False)
    description = Column(String, nullable=False)
    status = Column(String, nullable=False, default="False")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow)


