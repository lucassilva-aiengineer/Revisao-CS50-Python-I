# Revisão de sete dias 

import csv 


def gravando_arquivo_csv(nome_arquivo):

    """
        Gravando um arquivo csv
    """
    # Gravando o arquivo csv 
    
    nome = input("Indique um nome: ")
    endereco = input("Indique um endereco: ")

    with open(nome_arquivo, 'w', newline='', encoding='utf-8') as arquivo:

        csv_writer = csv.writer(arquivo)
        csv_writer.writerow([nome, endereco]) 



def lendo_arquivo_csv(nome_arquivo)-> None:

    with open(nome_arquivo, 'r', newline='', encoding= 'utf-8') as arquivo: 
        reader = csv.reader(arquivo)

        for row in reader:
            print(row[0], row[1]) # Oque o módulo csv faz?
                                # Ele quebra o csv em rows, 
                                # onde cada row se trata de uma lista
                                # que contém os valores das colunas 
                                # referentes a um índice epecífico, 
                                # por isso o valor de cada coluna pode 
                                # ser acessado por meio de um índice da lista. 

def adicionando_coisas_ao_csv(nome_arquivo)-> None:

    novo_nome = input("Indique um nome: ")
    novo_endereco = input("Indique um novo endereço: ")

    with open(nome_arquivo, 'a', newline= '', encoding= 'utf-8') as arquivo: 

        csv_writer = csv.writer(arquivo)
        csv_writer.writerow([novo_nome, novo_endereco])

def main():

    ARQUIVO_NOME = "revisao_sete_dias\\dia_2\\arquivos\\clientes.csv"
    # gravando_arquivo_csv(ARQUIVO_NOME)


    # Adicionando nova parte 

    adicionando_coisas_ao_csv(ARQUIVO_NOME)

    lendo_arquivo_csv(ARQUIVO_NOME)

if __name__ == "__main__":
    main()