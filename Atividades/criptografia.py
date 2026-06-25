mensagem = input("Digite a mensagem a ser criptografada: ")
chave = int(input("Digite a chave de deslocamento (ex: 3): "))

mensagem_criptografada = ""

for caractere in mensagem:
    
    if caractere.isupper():
        
        novo_codigo = (ord(caractere) - ord('A') + chave) % 26 + ord('A')
        mensagem_criptografada += chr(novo_codigo)
    
    elif caractere.islower():
        novo_codigo = (ord(caractere) - ord('a') + chave) % 26 + ord('a')
        mensagem_criptografada += chr(novo_codigo)
    else:
        
        mensagem_criptografada += caractere

print(f"\nMensagem criptografada: {mensagem_criptografada}")
