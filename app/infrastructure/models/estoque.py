from datetime import datetime  # Tipo usado na data de atualização

# Recursos do SQLAlchemy para colunas, chaves estrangeiras e regras da tabela
from sqlalchemy import DateTime, ForeignKey, UniqueConstraint, CheckConstraint, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

# Base declarativa: todas as tabelas do projeto herdam dela
from app.infrastructure.database import Base


class Estoque(Base):
    """Quantidade disponível de um produto em uma unidade específica.
    Cada par (unidade, produto) aparece uma única vez."""

    # Nome da tabela no MySQL
    __tablename__ = "estoque"

    # Regras extras da tabela
    __table_args__ = (
        # Impede duas linhas de estoque para o mesmo produto na mesma loja
        UniqueConstraint("unidade_id", "produto_id", name="uq_estoque_unidade_produto"),
        # O banco recusa estoque negativo
        CheckConstraint("quantidade >= 0", name="ck_estoque_quantidade_positiva"),
    )

    # Identificador único, gerado automaticamente pelo banco
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    # Loja dona deste estoque (aponta para unidades.id)
    unidade_id: Mapped[int] = mapped_column(ForeignKey("unidades.id"), nullable=False)

    # Produto guardado neste estoque (aponta para produtos.id)
    produto_id: Mapped[int] = mapped_column(ForeignKey("produtos.id"), nullable=False)

    # Quantidade disponível; começa em zero
    quantidade: Mapped[int] = mapped_column(nullable=False, default=0)

    # Data da última alteração, atualizada sozinha a cada UPDATE
    atualizado_em: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now(), onupdate=func.now()
    )

    # Loja a que este estoque pertence
    unidade = relationship("Unidade", back_populates="estoques")

    # Produto que está guardado neste estoque
    produto = relationship("Produto", back_populates="estoques")

    def __repr__(self) -> str:
        # Mostra o estoque de forma legível em prints e logs
        return f"<Estoque unidade={self.unidade_id} produto={self.produto_id} qtd={self.quantidade}>"
