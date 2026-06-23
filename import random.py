guarda_roupa = []

class roupas:
    def __init__(self, nome, marca, cor, tamanho): 
        self.nome = nome
        self.marca = marca
        self.cor = cor
        self.tamanho = tamanho
        
    def __str__(self):
        return f"{self.nome} - {self.cor} - {self.marca} - {self.tamanho}"

def adicionar_roupa(roupa):
    nome = input("Digite o nome da roupa: ")
    marca = input("Digite a marca da roupa: ")
    cor = input("Digite a cor da roupa: ")
    tamanho = input("Digite o tamanho da roupa: ")
    return guarda_roupa.append(roupas(nome, marca, cor, tamanho))

def eliminar_roupa(roupa):
    delete = input("Digite o nome da roupa que deseja eliminar: ")
    for roupa in guarda_roupa:
        if delete == roupa.nome:
            guarda_roupa.remove(roupa)
            return
        
def abrir_guarda_roupa():
    for roupa in guarda_roupa:
        print(roupa)
    return

escolha = print("Escolha uma opção: \n1 - Adicionar roupa\n2 - Eliminar roupa\n3 - Abrir guarda-roupa\n4 - Sair")
while True:
    escolha = int(input("Digite sua escolha: "))
    if escolha == 1:
        adicionar_roupa(roupas)
    elif escolha == 2:
        eliminar_roupa(roupas)
    elif escolha == 3:
        abrir_guarda_roupa()
    elif escolha == 4:
        break
