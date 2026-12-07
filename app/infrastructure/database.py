
# Configuração da conexão com o banco de dados

import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Carrega as variáveis do arquivo .env para o banco
load_dotenv()

# Busca o endereço do banco no .env.
# Se não encontrar, usa um banco local
URL_BANCO = os.getenv("DATABASE_URL")

# Verifica o banco usado 
usando_sqlite = URL_BANCO.startswith("sqlite")

# Cria o "motor"que se comunica com o banco.
motor = create_engine(
    URL_BANCO,
    connect_args={"check_same_thread": False} if usando_sqlite else {},
)

# Cria as sessões de comunicação com o banco
SessaoLocal = sessionmaker(
    autocommit=False,  # não salva automatico
    autoflush=False,   # não atualiza automaticamente
    bind=motor,        # liga as sessões ao motor criado acima
)

# Classe base que as tabelas vão puxar
Base = declarative_base()


def obter_sessao():
    """
    Abre uma sessão com o banco para cada requisição
    e garante que ela seja fechada no final, mesmo se der erro.
    """
    sessao = SessaoLocal()
    try:
        yield sessao  # entrega a sessão 
    finally:
        sessao.close()  # fecha a conexão 
