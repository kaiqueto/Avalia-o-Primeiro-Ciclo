# Conteúdo do arquivo: /Avalia-o-Primeiro-Ciclo/Avalia-o-Primeiro-Ciclo/src/sistemagerenciamento.py

class SistemaGerenciamento:
    def __init__(self):
        self.dados = []

    def adicionar_dado(self, dado):
        self.dados.append(dado)

    def remover_dado(self, dado):
        if dado in self.dados:
            self.dados.remove(dado)

    def listar_dados(self):
        return self.dados

    def buscar_dado(self, dado):
        return dado in self.dados

# Exemplo de uso
if __name__ == "__main__":
    sistema = SistemaGerenciamento()
    sistema.adicionar_dado("Exemplo 1")
    sistema.adicionar_dado("Exemplo 2")
    print(sistema.listar_dados())
    sistema.remover_dado("Exemplo 1")
    print(sistema.listar_dados())