# No: representa cada cliente armazenado.
class No: # A classe No cria um nó para armazenar os dados de um cliente.
    def __init__(self, nome, cpf, telefone, animal, especie):
        self.nome = nome
        self.cpf = cpf
        self.telefone = telefone
        self.animal = animal
        self.especie = especie
        self.atendido = False # Se já foi atendido | False: todo cliente começa com o status de não atendido.
        self.proximo = None # Referência para o próximo nó | - None: inicialmente, o nó não aponta para outro nó.


class ListaEncadeada: # controla a lista e suas operações.

    def __init__(self):
        self.inicio = None # aponta para o primeiro cliente.
        self.fim = None # aponta para o último cliente.
        self.quantidade = 0 # guarda o total de clientes cadastrados.

    # 1. CADASTRAR CLIENTE
    def cadastrar(self, nome, cpf, telefone, animal, especie):

        if self.buscar(cpf) is not None:
            print("\nErro: CPF ja cadastrado!")
            return

        novo = No(nome, cpf, telefone, animal, especie)

        if self.inicio is None:
            self.inicio = novo
            self.fim = novo
        else:
            self.fim.proximo = novo
            self.fim = novo

        self.quantidade += 1
        print("\nCliente cadastrado com sucesso!")

    # 2. BUSCAR CLIENTE
    def buscar(self, cpf):

        atual = self.inicio

        while atual is not None:
            if atual.cpf == cpf:
                return atual

            atual = atual.proximo

        return None

    # 3. REMOVER CLIENTE
    def remover(self, cpf):

        atual = self.inicio
        anterior = None

        while atual is not None:

            if atual.cpf == cpf:

                if anterior is None:
                    self.inicio = atual.proximo
                else:
                    anterior.proximo = atual.proximo

                if atual == self.fim:
                    self.fim = anterior

                self.quantidade -= 1

                if self.inicio is None:
                    self.fim = None

                print("\nCliente removido com sucesso!")
                return

            anterior = atual
            atual = atual.proximo

        print("\nCliente nao encontrado!")

    # 4. LISTAR CLIENTES
    def listar(self):

        if self.inicio is None:
            print("\nNenhum cliente cadastrado.")
            return

        atual = self.inicio

        print("\n===== CLIENTES CADASTRADOS =====")

        while atual is not None:

            status = "Atendido" if atual.atendido else "Aguardando"

            print(f"\nNome: {atual.nome}")
            print(f"CPF: {atual.cpf}")
            print(f"Telefone: {atual.telefone}")
            print(f"Animal: {atual.animal}")
            print(f"Especie: {atual.especie}")
            print(f"Status: {status}")

            atual = atual.proximo

    # 5. ATUALIZAR TELEFONE
    def atualizar(self, cpf, novo_telefone):

        cliente = self.buscar(cpf)

        if cliente is None:
            print("\nCliente nao encontrado!")
            return

        cliente.telefone = novo_telefone
        print("\nTelefone atualizado com sucesso!")

    # 6. REGISTRAR ATENDIMENTO
    def atender(self, cpf):

        cliente = self.buscar(cpf)

        if cliente is None:
            print("\nCliente nao encontrado!")
            return

        if cliente.atendido:
            print("\nEste cliente ja foi atendido!")
            return

        cliente.atendido = True
        print(f"\nAtendimento de {cliente.animal} registrado!")

    # 7. CONSULTAR QUANTIDADE
    def contar(self):

        print(f"\nTotal de clientes cadastrados: {self.quantidade}")


# SISTEMA PRINCIPAL

clinica = ListaEncadeada()




while True:

    print("\n========== VETMANAGER ==========")
    print("1 - Cadastrar cliente")
    print("2 - Buscar cliente")
    print("3 - Remover cliente")
    print("4 - Listar clientes")
    print("5 - Atualizar telefone")
    print("6 - Registrar atendimento")
    print("7 - Consultar quantidade")
    print("0 - Sair")
    print("================================")

    opcao = input("Escolha uma opcao: ").strip()

    if opcao == "1":

        nome = input("Nome do cliente: ")
        cpf = input("CPF: ")
        telefone = input("Telefone: ")
        animal = input("Nome do animal: ")
        especie = input("Especie do animal: ")

        clinica.cadastrar(
            nome, cpf, telefone, animal, especie
        )

    elif opcao == "2":

        cpf = input("Digite o CPF para buscar: ")
        cliente = clinica.buscar(cpf)

        if cliente is not None:
            print("\nCliente encontrado!")
            print("Nome:", cliente.nome)
            print("Animal:", cliente.animal)
            print("Telefone:", cliente.telefone)
        else:
            print("\nCliente nao encontrado!")

    elif opcao == "3":

        cpf = input("Digite o CPF para remover: ")
        clinica.remover(cpf)

    elif opcao == "4":

        clinica.listar()

    elif opcao == "5":

        cpf = input("CPF do cliente: ")
        telefone = input("Novo telefone: ")

        clinica.atualizar(cpf, telefone)

    elif opcao == "6":

        cpf = input("CPF do cliente: ")
        clinica.atender(cpf)

    elif opcao == "7":

        clinica.contar()

    elif opcao == "0":

        print("\nSistema encerrado. Obrigado!")
        break

    else:
        print("\nOpcao invalida! Tente novamente.")