
#Link do video de apresentação
#https://youtu.be/U1flOBk1yRA


from operacoesbd import *

criarConexao('127.0.0.1', 'root', 'Nail@1597', 'ouvidoria1')


def listarOuvidoria(conexao):
    consulta = "select * from ouvidoria1;"
    ouvidoria = listarBancoDados(conexao, consulta)

    if len(ouvidoria) == 0:
        print("Nenhuma manifestação cadastrada foi encontrada.")

    else:
        for item in ouvidoria:
            print(f"ID: {item[0]} - Nome: {item[1]} - Manifestação: {item[2]}")


# metodo para adicionar manifestações do cliente


def insertBancoDados(conexao):
    nome = input("Digite seu nome: ")
    manifestacao = input("Digite sua manifestação: ")

    consulta = 'insert into ouvidoria1 (nome, lista) values (%s, %s);'
    dados = [nome, manifestacao]

    novoId= insertNoBancoDados(consulta, conexao, dados)
    print("Manifestacao adicionada com sucesso, o seu ID é", novoId)


# metodo para remover a manifestação desejada
def removerManifestacao(conexao):
    try:
        ouvidoriaRemover = int(input("Digite o ID da manifestação que deseja remover: "))

        consulta = "delete from ouvidoria1 WHERE codigo = %s;"
        dados = [ouvidoriaRemover]

        # Verificar se existe antes de remover
        consultaVerifica = "SELECT * FROM ouvidoria1 WHERE codigo = %s;"
        resultado = listarBancoDados(conexao, consultaVerifica, [ouvidoriaRemover])

        if resultado:
            insertNoBancoDados(consulta, conexao, dados)
            print("Manifestação removida com sucesso!")
        else:
            print("ID da manifestação não encontrado")
    except ValueError:
        print("Por favor, digite um número válido")

# metodo para que o cliente pesquise a manifestação através do ID
def pesquisarManifestacao(conexao):
    try:
        ouvidoriaPesquisar = int(input("Digite o ID da manifestação que deseja pesquisar: "))

        consulta = "SELECT * FROM ouvidoria1 WHERE codigo = %s;"

        resultado = listarBancoDados(conexao, consulta, [ouvidoriaPesquisar])

        if resultado:
            print(f"ID: {resultado[0][0]} - Nome: {resultado[0][1]} - Manifestação: {resultado[0][2]}")
        else:
            print("ID da manifestação não encontrado")
    except ValueError:
        print("Por favor, digite um número válido")


# metodo para contar a quantidade de manifestações
def quantidade(conexao):
    consulta = "SELECT COUNT(*) FROM ouvidoria1;"
    resultado = listarBancoDados(conexao, consulta)
    
    if resultado:
        total = resultado[0][0]
        print(f"Total de manifestações cadastradas: {total}")
        return total
    else:
        print("Erro ao consultar quantidade de manifestações")
        return 0


# saida do programa
def saida(conexao):
    print("Saindo...")
    exit()