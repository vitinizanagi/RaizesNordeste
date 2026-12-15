from datetime import datetime
from sqlalchemy import Column, Integer, DateTime, ForeignKey, CheckConstraint
from sqlalchemy.orm import relationship 
from app.infrastructure.database import Base


class Fidelidade(Base):
    __tablename__ = "fidelidade"

    # Identificador único do registro de fidelidade
    id = Column(Integer, primary_key=True, autoincrement=True)

    # Cliente dono dos pontos. Cada cliente tem só um registro,
    # por isso o unique=True
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False, unique=True)

    # Saldo de pontos que o cliente pode usar agora
    pontos = Column(Integer, nullable=False, default=0)

    # Total de pontos já ganhos, contando os que foram usados.
    # Serve para relatórios e para níveis de cliente no futuro
    pontos_acumulados = Column(Integer, nullable=False, default=0)

    # Quando o cliente entrou no programa e quando o saldo mudou pela última vez
    criado_em = Column(DateTime, default=datetime.now)
    atualizado_em = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    __table_args__ = (
        # O saldo nunca pode ficar negativo
        CheckConstraint("pontos >= 0", name="ck_fidelidade_pontos_positivos"),
        CheckConstraint("pontos_acumulados >= 0", name="ck_fidelidade_acumulados_positivos"),
    )
    
    # Dono desta conta de fidelidade
    usuario = relationship("Usuario", back_populates="fidelidade")