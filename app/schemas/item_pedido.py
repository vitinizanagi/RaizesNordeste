from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class ItemPedidoCreate(BaseModel):
    """Item enviado pelo cliente ao abrir o pedido.
    O preço NÃO vem do cliente: o sistema busca no cadastro do produto."""
    produto_id: int = Field(..., gt=0)
    quantidade: int = Field(1, ge=1)  # Pelo menos 1 unidade
    observacao: str | None = Field(None, max_length=255)


class ItemPedidoResponse(BaseModel):
    """Item devolvido pela API, já com o preço registrado."""
    id: int
    produto_id: int
    quantidade: int
    preco_unitario: Decimal
    observacao: str | None

    # Permite criar o schema direto a partir do objeto do SQLAlchemy
    model_config = ConfigDict(from_attributes=True)
