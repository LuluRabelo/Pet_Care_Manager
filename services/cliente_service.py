from models.cliente import Cliente
from database.banco import Banco

class ClienteService():
    def __init__(self):
        self.arquivo = "clientes.json"

    def cadastrar(self, nome, cpf, telefone, endereco):
        clientes = Banco.carregar(self.arquivo)

        if len(clientes)==0:
            novo_id = 1

        else:
            maior_id = max(
            cliente["id_cliente"]
            for cliente in clientes
        )
            novo_id = maior_id + 1
        cliente = Cliente(
            novo_id, 
            nome,
            cpf, 
            telefone,
            endereco
        )
        clientes.append(cliente.to_dict())

        Banco.salvar(self.arquivo, clientes)
