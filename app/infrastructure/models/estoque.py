from datetime import datetime
from sqlalchemy import Column, Integer, DateTime, ForeignKey, UniqueConstraint, CheckConstraint
from sqlalchemy.orm import relationship  

from app.infrastructure.database import Base

class Estoque(Base):
    __tablename__ = "estoque"

    id = Column(Integer, primary_key=True, autoincrement=True)
    unidade_id = Column(Integer, ForeignKey("unidades.id"), nullable=False)
    produto_id = Column(Integer, ForeignKey("produtos.id"), nullable=False)
    quantidade = Column(Integer, nullable=False, default=0)
    atualizado_em = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    __table_args__ = (
        UniqueConstraint("unidade_id", "produto_id", name="uq_estoque_unidade_produto"),
        CheckConstraint("quantidade >= 0", name="ck_estoque_quantidade_positiva"),
    )

     # Loja a que este estoque pertence
    unidade = relationship("Unidade", back_populates="estoques")

    # Produto que está guardado neste estoque
    produto = relationship("Produto", back_populates="estoques")
