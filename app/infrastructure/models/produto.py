# Bibliotecas padrão do Python
import enum                    # Para criar a lista fixa de categorias
from datetime import datetime  # Tipo usado nas datas de criação/atualização
from decimal import Decimal    # Tipo preciso para dinheiro (evita erros do float)

# Recursos do SQLAlchemy para definir colunas e regras da tabela
from sqlalchemy import String, Text, Numeric, Boolean, DateTime, Enum, CheckConstraint, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

# Base declarativa: todas as tabelas do projeto herdam dela
from app.infrastructure.database import Base


class CategoriaProduto(str, enum.Enum):
    """Categorias permitidas no cardápio.
    Herdar de 'str' faz o valor ser salvo e retornado como texto (ex.: "PRATO")."""
    PRATO = "PRATO"
    LANCHE = "LANCHE"
    BEBIDA = "BEBIDA"
    SOBREMESA = "SOBREMESA"
    ACOMPANHAMENTO = "ACOMPANHAMENTO"


class Produto(Base):
    """Item do catálogo da rede.
    O produto é o mesmo para todas as lojas; a quantidade disponível
    em cada unidade fica na tabela Estoque."""

    # Nome da tabela no MySQL
    __tablename__ = "produtos"

    # Regras extras da tabela: o banco recusa preço zero ou negativo
    __table_args__ = (
        CheckConstraint("preco > 0", name="ck_produto_preco_positivo"),
    )

    # Identificador único, gerado automaticamente pelo banco
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    # Nome do produto: obrigatório, até 100 caracteres e sem repetição
    nome: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)

    # Descrição opcional (Text permite textos longos)
    descricao: Mapped[str | None] = mapped_column(Text)

    # Preço com até 10 dígitos, sendo 2 casas decimais (ex.: 99999999.99)
    preco: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)

    # Categoria obrigatória, limitada aos valores do enum acima
    categoria: Mapped[CategoriaProduto] = mapped_column(Enum(CategoriaProduto), nullable=False)

    # Exclusão lógica: em vez de apagar, marcamos como inativo
    ativo: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    # Data de criação, preenchida pelo próprio banco
    criado_em: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    # Data da última alteração, atualizada sozinha a cada UPDATE
    atualizado_em: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now(), onupdate=func.now()
    )

    # Relacionamento: lista de estoques deste produto em cada loja
    estoques = relationship("Estoque", back_populates="produto")

    def __repr__(self) -> str:
        # Mostra o produto de forma legível em prints e logs
        return f"<Produto {self.id} - {self.nome}>"
