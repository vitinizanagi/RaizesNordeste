import enum
from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field
from app.schemas.item_pedido import ItemPedidoCreate, ItemPedidoResponse



class CanalPedido(str, enum.Enum):
    """Canais aceitos pela API."""
    APP = "APP"        # App ou site
    TOTEM = "TOTEM"    # Autoatendimento na loja
    BALCAO = "BALCAO"  # Registrado pelo atendente


class StatusPedido(str, enum.Enum):
    """Etapas do pedido."""
    PENDENTE = "PENDENTE"
    PAGO = "PAGO"
    EM_PREPARO = "EM_PREPARO"
    PRONTO = "PRONTO"
    ENTREGUE = "ENTREGUE"
    CANCELADO = "CANCELADO"


class PedidoBase(BaseModel):
    """Campos comuns entre criação e resposta."""
    unidade_id: int = Field(..., gt=0)
    canal: CanalPedido
    observacao: str | None = Field(None, max_length=500)


class PedidoCreate(PedidoBase):
    """Dados recebidos ao abrir um pedido (POST).
    O valor_total NÃO vem do cliente: o sistema calcula pelos itens."""
    usuario_id: int | None = Field(None, gt=0)

    # Todo pedido precisa ter pelo menos um item
    itens: list[ItemPedidoCreate] = Field(..., min_length=1)



class PedidoStatusUpdate(BaseModel):
    """Mudança de status (PATCH), ex.: cozinha marcando como PRONTO."""
    status: StatusPedido


class PedidoResponse(PedidoBase):
    """Dados devolvidos pela API."""
    id: int
    usuario_id: int | None
    status: StatusPedido
    valor_total: Decimal
    criado_em: datetime
    atualizado_em: datetime

    # Permite criar o schema direto a partir do objeto do SQLAlchemy
    model_config = ConfigDict(from_attributes=True)

        # Itens do pedido, devolvidos junto com ele
    itens: list[ItemPedidoResponse] = []

