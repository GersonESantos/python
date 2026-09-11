# Mostra o título do sistema
print("=== BANCO DIGITAL ===")

# Pede o nome do cliente
nome = input("Digite seu nome: ")

# Define o saldo inicial
saldo = 1000

# Mostra uma mensagem para o cliente
print("Olá,", nome)

# Mostra o saldo
print("Seu saldo é R$", saldo)

# Solicita o valor do saque
saque = float(input("Digite o valor do saque: "))

# Verifica se existe saldo suficiente
if saque <= saldo:

    # Atualiza o saldo
    saldo = saldo - saque

    # Mostra o resultado
    print("Saque realizado com sucesso!")
    print("Saldo restante: R$", saldo)

else:

    # Informa que não existe saldo suficiente
    print("Saldo insuficiente!")