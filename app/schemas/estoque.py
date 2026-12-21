from datetime import datetime

# Recursos do Pydantic para validar os dados que chegam e saem da API
from pydantic import BaseModel, ConfigDict, Field


class EstoqueBase(BaseModel):
    """Campos comuns entre criação e resposta."""

    # IDs precisam ser números positivos
    unidade_id: int = Field(..., gt=0)
    produto_id: int = Field(..., gt=0)

    # Mesmo limite do banco: nunca negativo
    quantidade: int = Field(0, ge=0)


class EstoqueCreate(EstoqueBase):
    """Dados recebidos ao cadastrar um produto no estoque de uma loja (POST)."""
    pass


class EstoqueUpdate(BaseModel):
    """Atualização (PATCH): no estoque, só a quantidade muda.
    Trocar loja ou produto seria outro registro."""
    quantidade: int = Field(..., ge=0)


class EstoqueResponse(EstoqueBase):
    """Dados devolvidos pela API, incluindo os campos gerados pelo banco."""
    id: int
    atualizado_em: datetime

    # Permite criar o schema direto a partir do objeto do SQLAlchemy
    model_config = ConfigDict(from_attributes=True)
