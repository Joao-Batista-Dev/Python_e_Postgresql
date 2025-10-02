import psycopg2 #
import os
from dotenv import load_dotenv
from psycopg2 import Error

load_dotenv()

def conecta():
    try: 
        conn = psycopg2.connect(
            user=os.environ.get('DATABASE_USER'),
            password=os.environ.get('DATABASE_PASSWORD'),
            host=os.environ.get('DATABASE_HOST'),
            port=os.environ.get('DATABASE_PORTS'),
            database=os.environ.get('DATABASE_NAME'),
        )

        print('Conectado com a base de dados com sucesso!')
        
        return conn

    except Error as e:
        print(f'Ocorreu um error ao tentar se conectar com a base de dados {e}')

def encerra_conexao(conn):
    if conn:
        conn.close()
    print('Conexão com a base de dados encerrada!!')

