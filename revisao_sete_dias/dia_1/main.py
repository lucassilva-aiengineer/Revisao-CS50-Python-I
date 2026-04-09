from faker import Faker
from typing import List
# Primeira revisão do que foi visto a sete dias atrás. 




def lidando_com_arquivos_texto()-> None:

    nome_arquivo = "revisao_sete_dias\\dia_1\\arquivos\\emails.txt"


    def criando_arquivo_texto(arquivo_nome)-> None:

        faker = Faker('pt_BR')

        emails = [faker.email() for _ in range(100)]
        with open(arquivo_nome, 'w', encoding= 'utf-8') as arquivo:
            for email in emails:
                arquivo.write(f"{email}\n")



    def lendo_arquivo_texto(arquivo_nome)-> None:

        emails: List[str] = []
        with open(arquivo_nome, 'r', encoding= 'utf-8') as arquivo:

            for linha in arquivo: 
                emails.append(linha.rstrip()) #Nós removemos o \n da linha

        indice = 0
        for email in emails:
            print(f"{email} n° {indice}")
            indice += 1


        # Também poderia ser desta forma 

        for i in range(len(emails)):
            print(f"Email n° {1 if i == 0 else i}: {emails[i]}")


    def adicionando_arquivos(arquivo_nome: str)-> None:
        """
            Uma função que adciona linhas a um arquivo de texto 
            existente 
        """

        faker = Faker('en_US')

        emails = [faker.email() for _ in range(100)]
        with open(arquivo_nome, 'a', encoding= 'utf-8') as arquivo:
            for linha in emails:
                arquivo.write(f"{linha}\n")

        # O bloco with fecha o arquivo ao fim de sua execução. 



    # Já criamos um texto, com sem emails, se
    # criarmos outro o primeiro arquivo de texto será 
    # destruido. 

    # criando_arquivo_texto(nome_arquivo)

    # lendo_arquivo_texto(nome_arquivo)


    # Vamos ler o arquivo antes da adição adicionar 
    # e ler o arquivo novamente para vermos as adções 

    print("========= LENDO ARQUIVOS ANTES DA ADIÇÃO =========")
    lendo_arquivo_texto(nome_arquivo)
    adicionando_arquivos(nome_arquivo)
    print("========= LENDO ARQUIVO PÓS ADIÇÃO =========")
    lendo_arquivo_texto(nome_arquivo)


def main():

    lidando_com_arquivos_texto()

if __name__ == '__main__':
    main()

