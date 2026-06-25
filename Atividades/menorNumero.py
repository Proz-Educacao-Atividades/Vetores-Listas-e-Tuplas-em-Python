Lista = [float(x) for x in input("Digite os números separados por espaço: ").split()]



if Lista:
    menor = min(Lista)
    posicao = Lista.index(menor)
    print(f"O menor número é {menor} e sua posição é {posicao}")