valores = [float(x) for x in input("Digite os números separados por espaço: ").split()]

soma = sum(valores[::2])

print(f"Elementos nos índices pares: {valores[::2]}")
print(f"A soma dos elementos de índice par é: {soma}")


    
