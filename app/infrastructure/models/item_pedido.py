from sqlalchemy import Column, Integer, Numeric, ForeignKey, String
from sqlalchemy.orm import relationship

from app.infrastructure.database import Base


class ItemPedido(Base):
    __tablename__ = "itens_pedido"

    # Chave primária do item
    id = Column(Integer, primary_key=True, autoincrement=True)

    # Pedido ao qual este item pertence
    pedido_id = Column(Integer, ForeignKey("pedidos.id"), nullable=False)

    # Produto escolhido
    produto_id = Column(Integer, ForeignKey("produtos.id"), nullable=False)

    # Quantas unidades do produto
    quantidade = Column(Integer, nullable=False, default=1)

    # Preço do produto no momento da compra (não muda se o cardápio mudar)
    preco_unitario = Column(Numeric(10, 2), nullable=False)

    # Observação do item, ex.: "sem pimenta"
    observacao = Column(String(255), nullable=True)

    # ---------- Relacionamento ----------

    # Caminho de volta: do item para o pedido
    pedido = relationship("Pedido", back_populates="itens")
