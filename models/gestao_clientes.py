import pandas as pd
from .cliente import Cliente
from auxiliares.validacao import validar_dados

class GestaoClientes:
    def __init__(self): self.clientes = []
    def adicionar_cliente(self, n, e, i, c, nif):
        if any(x.email == e for x in self.clientes): return False
        self.clientes.append(Cliente(n, e, i, c, nif))
        return True
    def remover_cliente(self, e): self.clientes = [x for x in self.clientes if x.email != e]
    def get_clientes_dict(self): return [vars(c) for c in self.clientes]
    def to_dataframe(self): return pd.DataFrame(self.get_clientes_dict())
