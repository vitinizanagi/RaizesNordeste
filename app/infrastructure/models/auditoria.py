from datetime import datetime  # Tipo usado na data da ação
from typing import Optional    # Marca os campos que podem ficar vazios

# Recursos do SQLAlchemy para colunas, chaves e relacionamentos
from sqlalchemy import DateTime, ForeignKey, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

# Base declarativa: todas as tabelas do projeto herdam dela
from app.infrastructure.database import Base


class Auditoria(Base):
    """Registro de uma ação feita no sistema (quem, o quê, onde e quando)."""

    # Nome da tabela no MySQL
    __tablename__ = "auditoria"

    # Identificador único do registro
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    # Quem fez a ação. Fica vazio quando é o próprio sistema
    # ou um cliente não identificado (ex.: totem)
    usuario_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("usuarios.id"), nullable=True, index=True
    )

    # O que aconteceu, ex.: "LOGIN", "CRIAR_PEDIDO", "ESTORNO"
    acao: Mapped[str] = mapped_column(String(50), nullable=False, index=True)

    # Qual tabela foi afetada, ex.: "pedidos", "estoque"
    entidade: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)

    # ID do registro afetado nessa tabela
    entidade_id: Mapped[Optional[int]] = mapped_column(nullable=True)

    # Detalhes extras em texto livre ou JSON (ex.: valores antes/depois).
    # Atenção: nunca salve senhas ou dados sensíveis aqui
    detalhes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    # IP de origem da requisição (45 caracteres cabem até IPv6)
    ip_origem: Mapped[Optional[str]] = mapped_column(String(45), nullable=True)

    # Momento exato da ação (preenchido pelo banco)
    criado_em: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now(), nullable=False
    )

    # ---------- relacionamentos ----------

    # Usuário que fez a ação registrada
    usuario = relationship("Usuario", back_populates="auditorias")

    def __repr__(self) -> str:
        # Mostra o registro de forma legível em prints e logs
        return f"<Auditoria {self.acao} em {self.entidade}#{self.entidade_id}>"
