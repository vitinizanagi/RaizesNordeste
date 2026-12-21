import enum
from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class MetodoPagamento(str, enum.Enum):
    """Formas de pagamento aceitas."""
    PIX = "PIX"
    CARTAO = "CARTAO"
    DINHEIRO = "DINHEIRO"


class StatusPagamento(str, enum.Enum):
    """Situações possíveis de um pagamento."""
    PENDENTE = "PENDENTE"
    APROVADO = "APROVADO"
    RECUSADO = "RECUSADO"
    ESTORNADO = "ESTORNADO"


class PagamentoCreate(BaseModel):
    """Dados recebidos para iniciar um pagamento (POST).
    O valor NÃO vem do cliente: o sistema usa o valor_total do pedido."""
    pedido_id: int = Field(..., gt=0)
    metodo: MetodoPagamento


class PagamentoStatusUpdate(BaseModel):
    """Retorno do gateway (mock) mudando o status, ex.: APROVADO."""
    status: StatusPagamento


class PagamentoResponse(BaseModel):
    """Dados devolvidos pela API."""
    id: int
    pedido_id: int
    metodo: MetodoPagamento
    status: StatusPagamento
    valor: Decimal
    criado_em: datetime

    # Permite criar o schema direto a partir do objeto do SQLAlchemy
    model_config = ConfigDict(from_attributes=True)
