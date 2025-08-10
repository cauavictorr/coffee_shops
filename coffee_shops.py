# 1. BANCO DE DADOS

# Dicionário com o cardápio. Usando IDs numéricos como chaves.
cardapio = {
    1: {'nome': 'Expresso', 'preco': 5.50, 'descricao': 'Café puro e forte.'},
    2: {'nome': 'Cappuccino', 'preco': 8.00, 'descricao': 'Café com leite e uma camada de espuma.'},
    3: {'nome': 'Pão de queijo', 'preco': 4.00, 'descricao': 'Tradicional pão de queijo quentinho.'},
    4: {'nome': 'Bolo de Chocolate', 'preco': 6.50, 'descricao': 'Bolo macio de chocolate'},
    5: {'nome': 'Bolo de Cenoura', 'preco': 7.50, 'descricao': 'Bolo macio de Cenoura com calda de chocolate'}
}

# Dicionário para clientes, a chave é o nome.
clientes = {}
#Lista para pedidos
pedidos = []

# 2. FUNÇÕES DO SISTEMA

# Função para exibir os produtos disponíveis no cardápio
def exibir_cardapio():
    print("\n __CARDÁPIO COFFEE SHOPS TIA ROSA")
    print("-" * 35)
    for id_item, item in cardapio.items():
        print(f"ID: {id_item}. {item['nome']} - R$ {item['preco']:.2f}")
        print(f"  Descrição: {item['descricao']}")
        print("-" * 35)
        # Função para fazer um pedido e gerenciar os pontos de fidelidade.
def fazer_pedido():
    print("\n __NOVO PEDIDO")
    pedido_atual = []
    total_pedido = 0.0

    while True:
        exibir_cardapio()
        try: # Tentnado executar o bloco
            escolha = input("Digite o ID do item (ou '0' para finalizar): ")
            if escolha == '0':
                break

            id_escolhido = int(escolha)
            if id_escolhido in cardapio:
                item_escolhido = cardapio[id_escolhido]
                pedido_atual.append(item_escolhido)
                total_pedido += item_escolhido['preco']
                print(f"'{item_escolhido['nome']}' adicionado ao pedido!")
            else:
                print("Opção inválida. Escolha um ID válido.")
            
        except ValueError: # Se ocorrer um erro de valor
            print("Entrada inválida. Por favor, digite um número.")

    if not pedido_atual:
        print("Pedido cancelado.")
        return

    # Exibindo o resumo do pedido
    print("\n _RESUMO DO PEDIDO_")
    for item in pedido_atual:
        print(f"- {item['nome']} (R${item['preco']:.2f})")
    print(f"Total do pedido: R${total_pedido:.2f}")

    #  Pontos de Fidelidade
    nome_cliente = input("Qual o nome do cliente? (Deixe em branco para não usar a fidelidade): ").strip().capitalize()
    
    if nome_cliente in clientes:
        pontos_cliente = clientes[nome_cliente]['pontos']
        print(f"\nCliente {nome_cliente}, você tem {pontos_cliente} pontos disponíveis.")
        
        if pontos_cliente > 0:
            usar_pontos = input('Deseja usar seus pontos? (s/n): ').lower()
            if usar_pontos == 's':
                # Desconto de 10% por ponto
                desconto = pontos_cliente * 0.10
                total_com_desconto = total_pedido - desconto
                
                if total_com_desconto < 0:
                    total_com_desconto = 0.0
                    
                print(f"Desconto aplicado: R${desconto:.2f}. Novo total: R${total_com_desconto:.2f}")
                
                # Zera os pontos usados, já que foram trocados por desconto
                clientes[nome_cliente]['pontos'] = 0
                total_pedido = total_com_desconto # Atualiza o total
            else:
                print("Pontos não utilizados.")
        
        # Adiciona novos pontos após a finalização do pedido
        pontos_ganhos = int(total_pedido)  # 1 ponto por cada real
        clientes[nome_cliente]['pontos'] += pontos_ganhos
        print(f"Cliente '{nome_cliente}' ganhou {pontos_ganhos} pontos neste pedido!")
    
    elif nome_cliente:
        print(f"\nCliente '{nome_cliente}' não encontrado. Cadastre-se para ganhar pontos!")

    # Salvando o pedido
    pedidos.append({'itens': pedido_atual, 'total': total_pedido, 'cliente': nome_cliente})
    print("\nPedido realizado com sucesso!")

    # Função para adicionar um cliente
def cadastrar_cliente():
    print("\n __CADASTRO DE CLIENTE")
    nome = input("Digite o nome do cliente: ").strip().capitalize()
    if not nome:
        print("Nome não pode estar vazio.")
        return

    if nome in clientes:
        print(f"Cliente '{nome}' já está cadastrado.")
    else:
        telefone = input("Digite o telefone (opcional): ").strip()
        clientes[nome] = {
            'telefone': telefone,
            'pontos': 0
        }
        print(f"Cliente '{nome}' cadastrado com sucesso!")

        # Função para exibir a lista de clientes cadastrados
def exibir_clientes():

    if not clientes:
        print("\nNenhum cliente cadastrado ainda.")
        return
    
    print("\n __CLIENTES CADASTRADOS__ ")
    for nome, dados in clientes.items():
        print(f"Nome: {nome} | Telefone: {dados['telefone']} | Pontos: {dados['pontos']}")

        # Função para exibir o menu principal e as opções
def menu_principal():
    print("\n" + "-" * 30)
    print(" __BEM-VINDO AO COFFEE SHOPS TIA ROSA__ ")
    print("-" * 40)
    print("1 - Fazer um novo pedido")
    print("2 - Ver o cardápio")
    print("3 - Cadastrar um novo cliente")
    print("4 - Ver clientes cadastrados")
    print("5 - Sair")
    print("-" * 30)

    # Função principal que gerencia o fluxo do programa
def main():
    while True:
        menu_principal()
        try:
            opcao = input("Escolha uma opção: ")
            if opcao == '1':
                fazer_pedido()
            elif opcao == '2':
                exibir_cardapio()
            elif opcao == '3':
                cadastrar_cliente()
            elif opcao == '4':
                exibir_clientes()
            elif opcao == '5':
                print("Obrigado por usar o sistema. Até a próxima!")
                break
            else:
                print("Opção inválida. Escolha um número de 1 a 5.")
        except KeyboardInterrupt:
            print("\nEncerrando o programa.")
            break

# Bloco que inicia o programa
if __name__ == "__main__":
    main()