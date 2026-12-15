import enum
from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Enum
from sqlalchemy.orm import relationship

from app.infrastructure.database import Base

class PerfilUsuario(str, enum.Enum):
    CLIENTE = "CLIENTE"
    ATENDENTE = "ATENDENTE"
    COZINHA = "COZINHA"
    GERENTE = "GERENTE"
    ADMIN = "ADMIN"

class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=False, index=True)
    senha_hash = Column(String(255), nullable=False)  # nunca a senha pura
    perfil = Column(Enum(PerfilUsuario), nullable=False, default=PerfilUsuario.CLIENTE)

    # LGPD: consentimento para o programa de fidelidade
    consentimento_fidelidade = Column(Boolean, nullable=False, default=False)
    data_consentimento = Column(DateTime, nullable=True)

    ativo = Column(Boolean, nullable=False, default=True)
    criado_em = Column(DateTime, nullable=False, default=datetime.utcnow)

    # Todos os pedidos feitos por este usuário
    pedidos = relationship("Pedido", back_populates="usuario")

    # Conta de pontos do usuário. uselist=False faz vir um único objeto, e não uma lista
    fidelidade = relationship("Fidelidade", back_populates="usuario", uselist=False)

    # Histórico de ações feitas por este usuário
    auditorias = relationship("Auditoria", back_populates="usuario")


