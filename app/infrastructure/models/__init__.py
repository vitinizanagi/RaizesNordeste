# Importa todos os models num só lugar.
# Assim o SQLAlchemy conhece todas as classes antes de montar
# os relacionamentos (ex.: Unidade -> "Pedido").
from app.infrastructure.models.unidade import Unidade
from app.infrastructure.models.produto import Produto, CategoriaProduto
from app.infrastructure.models.usuarios import Usuario
from app.infrastructure.models.estoque import Estoque
from app.infrastructure.models.pedido import Pedido
from app.infrastructure.models.item_pedido import ItemPedido
from app.infrastructure.models.pagamento import Pagamento
from app.infrastructure.models.fidelidade import Fidelidade
from app.infrastructure.models.auditoria import Auditoria

# Lista do que o pacote exporta
__all__ = [
    "Unidade", "Produto", "CategoriaProduto", "Usuario", "Estoque",
    "Pedido", "ItemPedido", "Pagamento", "Fidelidade", "Auditoria",
]
