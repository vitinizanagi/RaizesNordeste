from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class FidelidadeMovimento(BaseModel):
    """Pontos para ganhar ou resgatar. Sempre positivo:
    a rota decide se a operação soma ou subtrai."""
    pontos: int = Field(..., gt=0)


class FidelidadeResponse(BaseModel):
    """Dados devolvidos pela API."""
    id: int
    usuario_id: int
    pontos: int
    pontos_acumulados: int
    criado_em: datetime
    atualizado_em: datetime

    # Permite criar o schema direto a partir do objeto do SQLAlchemy
    model_config = ConfigDict(from_attributes=True)
