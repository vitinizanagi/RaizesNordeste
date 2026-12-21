from datetime import datetime

# EmailStr confere se o e-mail tem formato válido
from pydantic import BaseModel, ConfigDict, EmailStr, Field

# Reaproveitamos o enum do model para os perfis ficarem iguais nos dois lugares
from app.infrastructure.models.usuarios import PerfilUsuario


class UsuarioBase(BaseModel):
    """Campos comuns entre criação e resposta."""

    # Mesmo limite do banco: String(100)
    nome: str = Field(..., min_length=2, max_length=100)

    # Formato de e-mail validado, até 150 caracteres como no banco
    email: EmailStr = Field(..., max_length=150)

    # Se não informar, o usuário nasce como CLIENTE
    perfil: PerfilUsuario = PerfilUsuario.CLIENTE

    # LGPD: só participa da fidelidade se marcar explicitamente
    consentimento_fidelidade: bool = False


class UsuarioCreate(UsuarioBase):
    """Dados recebidos no cadastro (POST).
    Recebemos a senha pura aqui; o serviço gera o hash antes de salvar."""
    senha: str = Field(..., min_length=8, max_length=72)  # 72 é o limite do bcrypt


class UsuarioUpdate(BaseModel):
    """Atualização parcial (PATCH): envie só o que quiser mudar."""
    nome: str | None = Field(None, min_length=2, max_length=100)
    email: EmailStr | None = Field(None, max_length=150)
    senha: str | None = Field(None, min_length=8, max_length=72)
    perfil: PerfilUsuario | None = None
    consentimento_fidelidade: bool | None = None
    ativo: bool | None = None


class UsuarioResponse(UsuarioBase):
    """Dados devolvidos pela API. A senha e o hash NUNCA aparecem aqui."""
    id: int
    ativo: bool
    data_consentimento: datetime | None
    criado_em: datetime

    # Permite criar o schema direto a partir do objeto do SQLAlchemy
    model_config = ConfigDict(from_attributes=True)
