from datetime import datetime
from sqlalchemy import Column, Integer, String, Numeric, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship

from app.infrastructure.database import Base


class Pedido(Base):
    __tablename__ = "pedidos"

    # Chave primária: sem ela dá o erro que apareceu
    id = Column(Integer, primary_key=True, autoincrement=True)

    # Cliente que fez o pedido (pode ser vazio no totem/balcão)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=True)

    # Loja onde o pedido foi feito
    unidade_id = Column(Integer, ForeignKey("unidades.id"), nullable=False)

    # Por onde o pedido chegou: "APP", "TOTEM" ou "BALCAO"
    canal = Column(String(20), nullable=False)

    # Situação atual, ex.: "PENDENTE", "PAGO", "CANCELADO"
    status = Column(String(30), nullable=False, default="PENDENTE")

    # Valor total do pedido
    valor_total = Column(Numeric(10, 2), nullable=False, default=0)

    # Observações do cliente, ex.: "sem cebola"
    observacao = Column(Text, nullable=True)

    # Datas de criação e da última alteração
    criado_em = Column(DateTime, default=datetime.now, nullable=False)
    atualizado_em = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    # ---------- relacionamentos ----------

    # Itens do pedido. Se o pedido for apagado, os itens vão junto
    itens = relationship("ItemPedido", back_populates="pedido", cascade="all, delete-orphan")

    # Todas as tentativas de pagamento deste pedido
    pagamentos = relationship("Pagamento", back_populates="pedido")

    # Cliente que fez o pedido (pode ser vazio no totem/balcão)
    usuario = relationship("Usuario", back_populates="pedidos")

    # Loja onde o pedido foi feito
    unidade = relationship("Unidade", back_populates="pedidos")

