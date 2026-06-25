VALORES = [float(x) for x in input("Digite os números separados por espaço: ").split()]

if VALORES:
    diferenca = max(VALORES) - min(VALORES)
    print(f"Maior: {max(VALORES)} | Menor: {min(VALORES)}")
    print(f"A diferença entre o maior e o menor elemento é: {diferenca}")
else:
    print("A lista está vazia.")