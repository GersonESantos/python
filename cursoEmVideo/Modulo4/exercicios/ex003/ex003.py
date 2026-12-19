class ContaBancaria:
    """
    Criar conta Bancaria
    """
    def __init__(self, id, nome, saldo = 0):
        self.id = id
        self.titular = nome
        self.saldo = saldo
    def __str__(self):
        return f"A conta {self.id} de {self.titular} tem R$ {self.saldo:,.2f} de saldo"
    def depositar(self, valor):
        self.saldo += valor
        print(f"Deposito de R${valor:,.2f} Autorizado na conta {self.id}")
    def sacar(self, valor):
        if valor > self.saldo:
            print(f"Saque NEGADO de R$ {valor:,.2f} ")
        else:
            self.saldo -= valor
c1 = ContaBancaria(id=123, nome="Gerson", saldo= 100)
c1.depositar(500)
c1.sacar(1000)
print(c1)