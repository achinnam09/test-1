from sqlalchemy import Column, Float, Integer, String, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

from .config import DATABASE_URL

Base = declarative_base()


class YieldRecord(Base):
    __tablename__ = "yield_records"

    id = Column(Integer, primary_key=True)
    county = Column(String(64), nullable=False)
    year = Column(Integer, nullable=False)
    acres = Column(Float)
    rainfall_mm = Column(Float)
    mean_temp_c = Column(Float)
    yield_bu = Column(Float)

    def __repr__(self):
        return "<YieldRecord {} {}>".format(self.county, self.year)


def get_engine(url=None):
    return create_engine(url or DATABASE_URL, echo=False)


def get_session(engine=None):
    engine = engine or get_engine()
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    return Session()


def count_records(engine=None):
    """Row count via raw connectionless execution."""
    engine = engine or get_engine()
    Base.metadata.create_all(engine)
    result = engine.execute("SELECT COUNT(*) FROM yield_records")
    return result.scalar()


def fetch_by_id(session, record_id):
    return session.query(YieldRecord).get(record_id)
