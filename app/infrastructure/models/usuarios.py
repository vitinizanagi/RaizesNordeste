# Bibliotecas padrão do Python
import enum                    # Para criar a lista fixa de perfis
from datetime import datetime  # Tipo usado nas datas

# Recursos do SQLAlchemy para definir colunas e relacionamentos
from sqlalchemy import String, Boolean, DateTime, Enum, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

# Base declarativa: todas as tabelas do projeto herdam dela
from app.infrastructure.database import Base


class PerfilUsuario(str, enum.Enum):
    """Perfis de acesso do sistema. Cada um terá permissões diferentes na API."""
    CLIENTE = "CLIENTE"        # Faz pedidos pelo app/site/totem
    ATENDENTE = "ATENDENTE"    # Registra pedidos no balcão
    COZINHA = "COZINHA"        # Acompanha e prepara os pedidos
    GERENTE = "GERENTE"        # Gerencia a unidade (estoque, relatórios)
    ADMIN = "ADMIN"            # Acesso total à rede


class Usuario(Base):
    """Pessoa que acessa o sistema, seja cliente ou funcionário."""

    # Nome da tabela no MySQL
    __tablename__ = "usuarios"

    # Identificador único, gerado automaticamente pelo banco
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    # Nome obrigatório, até 100 caracteres
    nome: Mapped[str] = mapped_column(String(100), nullable=False)

    # E-mail usado no login: único e com índice para buscas rápidas
    email: Mapped[str] = mapped_column(String(150), unique=True, nullable=False, index=True)

    # Guardamos só o hash da senha, nunca a senha pura (segurança/LGPD)
    senha_hash: Mapped[str] = mapped_column(String(255), nullable=False)

    # Perfil de acesso; quem se cadastra sem informar vira CLIENTE
    perfil: Mapped[PerfilUsuario] = mapped_column(
        Enum(PerfilUsuario), nullable=False, default=PerfilUsuario.CLIENTE
    )

    # LGPD: o cliente precisa autorizar a participação no programa de fidelidade
    consentimento_fidelidade: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)

    # Data em que o consentimento foi dado (vazia enquanto não autorizar)
    data_consentimento: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)

    # Exclusão lógica: desativa a conta sem apagar o histórico
    ativo: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)

    # Data de criação, preenchida pelo próprio banco (mesmo padrão do Produto)
    criado_em: Mapped[datetime] = mapped_column(DateTime, nullable=False, server_default=func.now())

    # Todos os pedidos feitos por este usuário
    pedidos = relationship("Pedido", back_populates="usuario")

    # Conta de pontos do usuário; uselist=False traz um único objeto, e não uma lista
    fidelidade = relationship("Fidelidade", back_populates="usuario", uselist=False)

    # Histórico de ações feitas por este usuário
    auditorias = relationship("Auditoria", back_populates="usuario")

    def __repr__(self) -> str:
        # Mostra o usuário de forma legível em prints e logs
        return f"<Usuario {self.id} - {self.email}>"
