ListaA = [float(x) for x in input("Digite os números para a Lista A: ").split()]
ListaB = [float(x) for x in input("Digite os números para a Lista B: ").split()]

print("Antes:", ListaA)
print("Antes:", ListaB)

ListaA, ListaB = ListaB, ListaA

print("Depois:", ListaA)
print("Depois:", ListaB)