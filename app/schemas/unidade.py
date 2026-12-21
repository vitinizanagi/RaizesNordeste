from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


# Campos que toda unidade tem, usados como base nos outros schemas
class UnidadeBase(BaseModel):
    nome: str = Field(max_length=100)
    # CNPJ só com números, exatamente 14 dígitos
    cnpj: str = Field(min_length=14, max_length=14, pattern=r"^\d{14}$")
    endereco: str = Field(max_length=200)
    cidade: str = Field(max_length=100)
    # Sigla do estado, ex.: "PE", "BA"
    uf: str = Field(min_length=2, max_length=2)
    # O telefone é opcional
    telefone: str | None = Field(default=None, max_length=20)
    # Se ninguém informar, a unidade é filial e começa ativa
    eh_matriz: bool = False
    ativa: bool = True


# Dados que a API recebe ao cadastrar uma nova unidade
class UnidadeCreate(UnidadeBase):
    pass


# Dados que a API devolve, já com o que o banco gera sozinho
class UnidadeResponse(UnidadeBase):
    id: int
    criado_em: datetime
    atualizado_em: datetime

    # Permite converter direto do model SQLAlchemy para este schema
    model_config = ConfigDict(from_attributes=True)

