class Cliente():
    def __init__(self, id_cliente, nome, cpf, telefone, endereco):
        self.id_cliente = id_cliente
        self.nome = nome
        self.cpf = cpf
        self.telefone = telefone
        self.endereco = endereco

    def to_dict(self):
        return{
            "id_cliente": self.id_cliente,
            "nome": self.nome,
            "cpf": self.cpf,
            "telefone":self.telefone,
            "endereço":self.endereco
     
     #Chamar o método pela classe
    @classmethod   }
    def from_dict(cls, dados):
        return cls(
         dados["id_cliente"],
         dados["nome"],
         dados["cpf"],
         dados["telefone"],
         dados["endereço"]
        )
        
     