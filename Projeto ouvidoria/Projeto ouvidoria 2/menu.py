
#Link do video de apresentação
#https://youtu.be/U1flOBk1yRA


#Nailton Wallison Santos Oliveira
from socket import create_connection

from funções import *
from operacoesbd import *


conexao = criarConexao('127.0.0.1', 'root', 'Nail@1597', 'ouvidoria1')

#criação da lista do sistema



#início do while
while True:

    #menu do sistema para o cliente
    print("\n==Sistema de ouvidoria==")
    print("\n1)Listar manifestação","\n2)Adicionar manifestação","\n3)Excluir manifestações", "\n4)Pesquisar manifestações", "\n5)Quantidade"
          "\n6)Sair")
    opcao = int(input("Digite sua opção: "))
    print("A opção escolhida foi", opcao)

    if opcao == 1:
        listarOuvidoria(conexao)

    elif opcao == 2:
        insertBancoDados(conexao)

    elif opcao == 3:
        removerManifestacao(conexao)

    elif opcao == 4:
        pesquisarManifestacao(conexao)

    elif opcao == 5:
        quantidade(conexao)

    elif opcao == 6:
        saida(conexao)

    else:
        print("Número inválido")


encerrarConexao(conexao)
