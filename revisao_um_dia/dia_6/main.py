from __future__ import annotations
from typing import List
# Revisando conceitos de Programação Orientada a objetos 





class Funcionario:

    objetos_criados: List[Funcionario] = []
    def __init__(self, nome: str= "nome", idade: int= 20, numero_telefone: str= "000000-0000", salario: float= 20000):

        self.__nome = nome 
        self.__idade = idade 
        self.__numero_telefone = numero_telefone 
        self.__salario = salario 


    def __repr__(self):

        return f"""
            
        """