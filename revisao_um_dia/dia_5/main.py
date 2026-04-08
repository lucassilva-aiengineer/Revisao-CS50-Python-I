from faker import Faker 


# Revisão orientação a objetos. 
class Pessoa:

    # Atributo de classe
    qntd_pessoas = 0

    # Parâmetros 
    def __init__(self, nome: str, idade: int, cpf: str, senha: str):

        # Atributo de instância
        # Atributos privados 
        self.__nome = nome 
        self.__idade = idade
        self.__cpf = cpf 
        self.__senha = senha 

        Pessoa.qntd_pessoas += 1 


# Lembre-se do agente de fronteira 
# Algo entre a visualização 


    # Métodos de leitura os getters 

    @property 
    def nome(self)-> str:

        senha = input("Indique a senha de acesso: ")

        if senha == self.__senha:

            return self.__nome 

        else: 

            return "Acesso Negado!"

    @property 
    def idade(self)-> int:
        return self.__idade 

    @property 
    def cpf(self):
        return self.__cpf 


    # Métodos de escrita - setter 

    @nome.setter 
    def nome(self, nv_nome)-> None:

        """
            Alterando o nome do objeto, como estamos entre o que o 
            usuário escreve e a inscrição do que é dito no atributo, 
            nós somos capazes de barrar a alteração destes atributos. 
        """

        nomes_nao_autorizados = ["nome1", "nome2", "nome3"]
        if not nv_nome in nomes_nao_autorizados:
            self.__nome = nv_nome 

        else:
            print("Nome não autorizado!")


    @idade.setter 
    def idade(self, nv_idade)-> None:
        self.__idade = nv_idade 

    @cpf.setter 
    def cpf(self, nv_cpf)-> None: 
        self.__cpf = nv_cpf 


    # E nós temos os métodos, são o comportamento dos objetos e alteram os atributos ou criam novos. 

    def relatorio(self):

        return f"""Nome: {self.__nome}
Idade: {self.__idade}
cpf: {self.__cpf}"""


# faker = Faker('pt_BR')
faker = Faker('en_US')

pessoa_1 = Pessoa("Mateus", 20, faker.name_male(), "1234")

# Acessando os atributos 

print(f"Nome: {pessoa_1.nome}")

# Alterando 

pessoa_1.nome = input("Indique o novo nome: ")

print(f"{pessoa_1.nome}")



print(pessoa_1.relatorio())