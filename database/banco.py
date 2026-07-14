import os
import json
class Banco:
    @staticmethod
    def carregar(nome_arquivo):
        caminho = os.path.join("data", nome_arquivo)
        if not os.path.exists(caminho):
            return []
        
        with open (
            caminho, "r", encoding="utf-8"
        ) as arquivo:
            return json.load(arquivo)
        
    @staticmethod
    def salvar(nome_arquivo, dados):
        caminho = os.path.join("data", nome_arquivo)
        with open(caminho, "w", encoding="utf-8") as arquivo:
            json.dump(dados, arquivo, indent=4, ensure_ascii=False)