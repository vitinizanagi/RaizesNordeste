import enum
from datetime import datetime
from decimal import Decimal
from sqlalchemy import String, Text, Numeric, Boolean, DateTime, Enum, CheckConstraint, func
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.orm import relationship  

from app.infrastructure.database import Base


class CategoriaProduto(str, enum.Enum):
    PRATO = "PRATO"
    LANCHE = "LANCHE"
    BEBIDA = "BEBIDA"
    SOBREMESA = "SOBREMESA"
    ACOMPANHAMENTO = "ACOMPANHAMENTO"


class Produto(Base):
    """Item do catálogo da rede. Disponibilidade por unidade fica em Estoque."""
    __tablename__ = "produtos"
    __table_args__ = (
        CheckConstraint("preco > 0", name="ck_produto_preco_positivo"),
    )

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    descricao: Mapped[str | None] = mapped_column(Text)
    preco: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)  # Numeric evita erro de arredondamento
    categoria: Mapped[CategoriaProduto] = mapped_column(Enum(CategoriaProduto), nullable=False)
    ativo: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)  # exclusão lógica
    criado_em: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    atualizado_em: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now(), onupdate=func.now()
    )

    def __repr__(self) -> str:
        return f"<Produto {self.id} - {self.nome}>"

    # Estoque deste produto em cada loja
    estoques = relationship("Estoque", back_populates="produto")
