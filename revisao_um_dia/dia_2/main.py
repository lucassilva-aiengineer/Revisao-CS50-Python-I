# Revisão dia 2 

import re 

# Expressões Regulares ou regex se trata de um forma 
# de criar padrões de strings e verificar se algumas strings 
# seguem ou não este padrão. 


def verificador_email_pro(email):

    """
        Vamos criar um email fictcíl padrão para a 
        UFRJ e outro para a UFG. nome.ufg.br ou nome.ufrj.br
    """

    # (ufg|ufrj) indica que ou ufg ou ufrj será aceito. 
    if re.search(r"[a-zA-Z0-9^@]+\.(ufg|ufrj)\.br", email):

        # [^@] Indica que qualquer carcter exceto o @ é 
        # aceito. 
        return "Email válido!"

    # else:
    #     print("Email inválido!")

    return "Email inválido!"


# A sintaxe das expressões regulares:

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

def main():

    email_user = input("Indique o seu email: ")
    print(verificador_email_pro(email_user))


if __name__ == '__main__':
    main()