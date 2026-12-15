from datetime import datetime
from sqlalchemy import Column, Integer, DateTime, ForeignKey, String, Text
from sqlalchemy.orm import relationship 
from app.infrastructure.database import Base


class Auditoria(Base):
    __tablename__ = "auditoria"

    # Identificador único do registro
    id = Column(Integer, primary_key=True, autoincrement=True)

    # Quem fez a ação. Pode ficar vazio quando é o próprio sistema
    # ou um cliente não identificado (ex.: totem)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=True)

    # O que aconteceu, ex.: "LOGIN", "CRIAR_PEDIDO", "ESTORNO"
    acao = Column(String(50), nullable=False)

    # Qual tabela foi afetada, ex.: "pedidos", "estoque"
    entidade = Column(String(50), nullable=True)

    # ID do registro afetado nessa tabela
    entidade_id = Column(Integer, nullable=True)

    # Detalhes extras em texto livre ou JSON, ex.: valores antes/depois.
    # Atenção: nunca salve senhas ou dados sensíveis aqui
    detalhes = Column(Text, nullable=True)

    # IP de onde veio a requisição, útil para investigar acessos suspeitos
    ip_origem = Column(String(45), nullable=True)  # 45 caracteres cabem até IPv6

    # Momento exato da ação
    criado_em = Column(DateTime, default=datetime.now, nullable=False)

    # Usuário que fez a ação registrada
    usuario = relationship("Usuario", back_populates="auditorias")
