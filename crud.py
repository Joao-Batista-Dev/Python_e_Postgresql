from database import conecta, encerra_conexao # importando o nosso database 

"""CRUD
C - CREATE
R - READ
U - UPDATE
D - DELETE
"""

def main():
    conection = conecta()

    cursor = conection.cursor()

    def inserir_acoes(ticker, nome_empresa, setor, preco, data_cotacao):
        cmd_inserir = "INSERT INTO acoes_b3 (ticker, nome_empresa, setor, preco, data_cotacao) VALUES (%s, %s, %s, %s, %s);"

        values = ticker, nome_empresa, setor, preco, data_cotacao

        cursor.execute(cmd_inserir, values)
        
        conection.commit()
        print("Dados insiridos com sucesso")

    def selecionar():
        cmd_selecionar = "SELECT ticker, nome_empresa, setor, preco, data_cotacao FROM acoes_b3;"

        cursor.execute(cmd_selecionar)

        acoes = cursor.fetchall()

        for acao in acoes:
            print(acao) 
        
        return acao
    
    def atualizar(novo_preco, ticker):
        cmd_atualizar = f"UPDATE acoes_b3 SET preco={novo_preco} WHERE ticker='{ticker}';"

        cursor.execute(cmd_atualizar)

        conection.commit()

    def deletar(id):
        cmd_deletar = f"DELETE FROM acoes_b3 WHERE id='{id}';"

        cursor.execute(cmd_deletar)

        conection.commit()
        print('Registro DELETADO do banco de daods!')


    # insert
    #inserir_acoes('ITUB4', 'Banco do Itau', 'Financeiro', 35.15, '2025-10-02')
    # select
    # selecionar()

    # update
    # atualizar(25.15, 'ITUB4')
    # select
    selecionar()

    # delete
    # delete('ITUB4')

    encerra_conexao(conection)


if __name__ == '__main__':
    main()