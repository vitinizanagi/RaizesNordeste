from datetime import datetime
from sqlalchemy import Column, Integer, Numeric, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship

from app.infrastructure.database import Base


class Pagamento(Base):
    __tablename__ = "pagamentos"

    # Chave primária do pagamento
    id = Column(Integer, primary_key=True, autoincrement=True)

    # Pedido que está sendo pago
    pedido_id = Column(Integer, ForeignKey("pedidos.id"), nullable=False)

    # Forma de pagamento, ex.: "PIX", "CARTAO", "DINHEIRO"
    metodo = Column(String(20), nullable=False)

    # Situação, ex.: "PENDENTE", "APROVADO", "RECUSADO", "ESTORNADO"
    status = Column(String(20), nullable=False, default="PENDENTE")

    # Valor cobrado
    valor = Column(Numeric(10, 2), nullable=False)

    # Data da tentativa de pagamento
    criado_em = Column(DateTime, default=datetime.now, nullable=False)

    # ---------- Relacionamento ----------

    # Caminho de volta: do pagamento para o pedido
    pedido = relationship("Pedido", back_populates="pagamentos")
