from datetime import datetime
from decimal import Decimal

# Recursos do Pydantic para validar os dados que chegam e saem da API
from pydantic import BaseModel, ConfigDict, Field

# Reaproveitamos o mesmo enum do model, assim as categorias ficam iguais nos dois lugares
from app.infrastructure.models.produto import CategoriaProduto


class ProdutoBase(BaseModel):
    """Campos comuns entre criação e resposta."""

    # Mesmo limite do banco: String(100)
    nome: str = Field(..., min_length=2, max_length=100)

    # Opcional, igual ao model
    descricao: str | None = None

    # Precisa ser maior que zero e ter no máximo 10 dígitos com 2 decimais,
    # igual ao Numeric(10, 2) + CheckConstraint do banco
    preco: Decimal = Field(..., gt=0, max_digits=10, decimal_places=2)

    # Só aceita os valores do enum (PRATO, LANCHE, BEBIDA...)
    categoria: CategoriaProduto

    # Por padrão, todo produto novo já nasce ativo
    ativo: bool = True


class ProdutoCreate(ProdutoBase):
    """Dados recebidos ao cadastrar um produto (POST)."""
    pass


class ProdutoUpdate(BaseModel):
    """Dados para atualização parcial (PATCH).
    Todos os campos são opcionais: envia só o que quiser mudar."""
    nome: str | None = Field(None, min_length=2, max_length=100)
    descricao: str | None = None
    preco: Decimal | None = Field(None, gt=0, max_digits=10, decimal_places=2)
    categoria: CategoriaProduto | None = None
    ativo: bool | None = None


class ProdutoResponse(ProdutoBase):
    """Dados devolvidos pela API, incluindo os campos gerados pelo banco."""
    id: int
    criado_em: datetime
    atualizado_em: datetime

    # Permite criar o schema direto a partir do objeto do SQLAlchemy
    model_config = ConfigDict(from_attributes=True)
