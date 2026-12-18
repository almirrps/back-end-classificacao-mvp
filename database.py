from datetime import datetime, timezone
from sqlalchemy import create_engine, Column, Integer, Float, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "sqlite:///predicoes_recompra.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class PredicaoCliente(Base):
    __tablename__ = "predicoes_clientes"

    id = Column(Integer, primary_key=True, index=True)
    recencia = Column(Integer, nullable=False)
    frequencia = Column(Integer, nullable=False)
    valor_monetario = Column(Float, nullable=False)
    qtd_itens = Column(Integer, nullable=False)
    variedade_produtos = Column(Integer, nullable=False)
    ticket_medio = Column(Float, nullable=False)
    is_uk = Column(Integer, nullable=False)
    classe_prevista = Column(Integer, nullable=False)
    probabilidade_recompra = Column(Float, nullable=False)
    criado_em = Column(DateTime, default=lambda: datetime.now(timezone.utc))


def init_db():
    Base.metadata.create_all(bind=engine)