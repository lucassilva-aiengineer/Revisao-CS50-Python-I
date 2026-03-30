import re
import sys 
import time 
# Quarta revisão de um dia. 


# Expressões regulares, são uma forma muito interessante 
# de criar padrões e de verificar se estes padrões estam sendo 
# seguidos por outras strings. 


# Para específicarmos estes formatos nós utilizamos uma sintaxe 
# especial. 


# Tabela de símbolos 

# . Qualquer carcter exceto a nova linha 
# * 0 ou mais repetições 
# + Uma ou mais repetições. 
# ? Zero ou uma repetição. 
# {m} m repetições 
# {m, n} m-n repetições 
# ^ começo da string 
# $ final da string 
# [] Conjunto de carcteres que podem ser aceitos. 
# [^A] Complementando o conjunto. 
# [^A], neste caso posso incluir qualquer caractere exceto a letra A. 

# Outros símbolos da sintáxe das experessões regulares.
# 
# \d valor decimal 
# \D digito não decimal 
# \s carcteres de espaço em branco 
# \S um caracter que não é espaço em branco.
# \w carcteres de palavras [a-zA-Z0-1], e outros como, underscores. 
# \W algo que não é um caracter de palavra

# (edu|usa|br|ufg) Para alternarmos uma parte de carcter aceitável 


def verificar_id(entrada_id):

    if re.search(r"^.+@instagram$", entrada_id): 
        print("Nome de usuário aceito!") 


    else:
        print("Nome de usuário inválido!")


def verificar_email(email_verificar):

    """
        Verificando se um email segue um 
        padrão específicado da seguinte forma: 

        nome@doscente.ufg.br
    """

    # \w aceitamos qualquer de a - z, de A - Z ou de 0 - 9. 
    if re.search(r"^\w+@doscente\.ufg\.br$", email_verificar):

        print("Email válido!")

    else: 
        print("Este email não está no formato correto!")


def verificador_email_1(email_verificar: str)-> None:

    """
        Testando outras coisas na verificação
        de expressões.
    """

    # Restrigindo alguns carcteres

    if re.search(r"^[^A]+@gmail\.com$", email_verificar):
        print("Email válido!")

    else:
        print("Email não válido!")


def verificador_email_2(email_verificar: str)-> bool:

    """
        Verificando um padrão mais complexo.  
        PADRÃO: lucas@harvard.edu
    """
    # Criando um padrão mais específico que é dotado de algumas 
    # alternâncias. 

    # Utilizando um ternary. 
    return True if re.search(r"^\w+@harvard\.edu", email_verificar) else False




def main():

    # nome_usuario = sys.argv[1]
    # verificar_id(nome_usuario)

    # verificar_email(nome_usuario)

    # email_verificar = input("Indique um nome: ")
    # verificador_email_1(email_verificar)

    try:
        assert verificador_email_2("lucas@harvad.edu") == True, "A função retornaria True \
caso estivesse tudo certo"

    except AssertionError as message:
        print(message)

    else:
        print("Nenhum erro encontrado!")
        time.sleep(2) 

    finally:
        print("Código executado!")





if __name__ == '__main__':
    main()