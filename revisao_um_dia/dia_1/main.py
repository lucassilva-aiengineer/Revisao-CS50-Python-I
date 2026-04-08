# Expressões regulares - Regex

# Primeira revisão do dia 1

import re 
import time 
import sys
def verificar_email_1(email)-> None:

    """
        Qual a melhor forma de verificar um email?
    """

    if (".") in email and ("@") in email:
        print(f"O email {email} é válido!")
        time.sleep(1)

    else:
        print(f"O email {email} não é válido!")

def verificar_email_2()-> None:

    # O que são os regex e para o que ele serve?
    # Os regex são expressões regulares que pelas quais é possível 
    # criar padrões e cerificar se esses padrões são seguidos por alguma string. 

    # E para específicar estes padrões temos uma sintaxe específica. 

    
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

    # if re.search("padrão_procurado", string_verificada)

    # [A-Z] pode-se receber qualquer carcter de A até Z 
    # [a-z] recepciona qualquer carcter de a-z 
    # [0-9] recepciona qualquer carcter de 0-9
    # [abcde] recepciona os carcteres descritos. 

    """
        Vamos procurar o email de uma empresa específica:
        nome@empresa.br
    """
    # if re.search(r"[a-zA-Z0-9]+@nome_empresa\.br", email): 
    #     print("Email válido!") 

    # Nós podemos substituir tudo isto [a-zA-Z0-9] por w 
    try: 
        email = sys.argv[1]
        
        if re.search(r"^\w+@nome_empresa\.br$", email): 

            # ^ Isso significa que a string modelo começa aqui 
            # $ significa que a string modelo começa aqui
            print("Email válido!") 

        else: 
            print("Email inválido!")

    except IndexError as message:
        print(message)
        print("Indique um nome de email...")




def main():

    # email = input("Indique um email: ")
    # verificar_email_1(email) 

    verificar_email_2()


if __name__ == '__main__':
    main()