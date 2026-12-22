from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class AuditoriaResponse(BaseModel):
    """Dados devolvidos pela API (só leitura: auditoria é criada pelo sistema)."""
    id: int
    usuario_id: Optional[int] = None
    acao: str
    entidade: Optional[str] = None
    entidade_id: Optional[int] = None
    detalhes: Optional[str] = None
    ip_origem: Optional[str] = None
    criado_em: datetime

    # Permite criar o schema direto a partir do objeto do SQLAlchemy
    model_config = ConfigDict(from_attributes=True)
