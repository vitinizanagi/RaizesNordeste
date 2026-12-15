from datetime import datetime
from sqlalchemy import String, Boolean, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.orm import relationship 

from app.infrastructure.database import Base


class Unidade(Base):
    """Loja da rede Raízes do Nordeste (matriz ou filial)."""
    __tablename__ = "unidades"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String(100), nullable=False)
    cnpj: Mapped[str] = mapped_column(String(14), unique=True, nullable=False)  # só números
    endereco: Mapped[str] = mapped_column(String(200), nullable=False)
    cidade: Mapped[str] = mapped_column(String(100), nullable=False)
    uf: Mapped[str] = mapped_column(String(2), nullable=False)
    telefone: Mapped[str | None] = mapped_column(String(20))
    eh_matriz: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    ativa: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    criado_em: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    atualizado_em: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now(), onupdate=func.now()
    )

    def __repr__(self) -> str:
        return f"<Unidade {self.id} - {self.nome}>"

    # Todos os pedidos feitos nesta unidade (loja)
    pedidos = relationship("Pedido", back_populates="unidade")
    
    # Estoque de cada produto nesta loja
    estoques = relationship("Estoque", back_populates="unidade")

