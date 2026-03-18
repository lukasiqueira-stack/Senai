estoque = {}

print("Seja bem vindo ao Sistema de estoque! Desenvolvido por Luka P.S ")
while True:
    operacao = input ("Deseja registar uma entrada ou uma saida de produtos? (Digite 'entrada' ou 'saida') ou 'sair'").lower()

    if operacao not in ['entrada', 'saida']:
        print("operacao invalida.")
        continue

    if operacao == 'sair':
        break
    produto = input("nome do produto: ").strip()
    qtd = int(input("quantidade: "))


    if operacao == 'entrada':
        estoque[produto] = estoque.get(produto, 0) + qtd
    elif operacao == 'saida':
        if estoque.get(produto, 0) >= qtd:
            estoque[produto] -= qtd
        else:
            print("Erro:produto inexistente ou estoque insuficiente.", produto)

print("\n ---Estoque Final ---")
for p, q in estoque.items():
    print(f"{p}: {q}")
      

                                                                                                                                                                                                                