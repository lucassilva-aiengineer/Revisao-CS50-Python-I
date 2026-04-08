# Expressões Regulares


import re 

# O método search do módulo de expressões regulares comporta três argumentos princípais 
# o padrão esperado, a string comparada e as flags que são uma forma de configuração 
# interna  



# As epressões regulares são representadas por meio de uma 
# sintaxe própria. 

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


# Exemplo  

# A flag IGNORECASE SERVE para que as que o estílo 
# de grafia se uppercase ou lower case, sejam ignorados. 

def verificar_email(email):

    if re.search(r"^\w+@(ufg|harvard|ufrj)\.edu$", email, re.IGNORECASE):

        print("Email válido!")

    else: 
        print("Email inválido!")



def main():

    email = input("Indique o seu endereço de email: ")
    verificar_email(email)


if __name__ == '__main__':
    main()
