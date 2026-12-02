class Wallet:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def transfer(self, other_wallet, amount):
        if self.balance >= amount:
            self.balance -= amount
            other_wallet.balance += amount
            print(f"{self.name} a transferat {amount} lei catre {other_wallet.name}")
        else:
            print("Fonduri insuficiente!")

    def show_balance(self):
        print(f"{self.name}: {self.balance} lei")

# Create users and initialize their wallets
ana = Wallet("Ana", 300)
mihai = Wallet("Mihai", 150)
dumitru = Wallet("Dumitru", 500)

# Perform money transfers
ana.transfer (mihai,  100)
dumitru.transfer (ana,  200)
mihai.transfer (dumitru,  50)
print()

 # Display the final wallet balances
ana.show_balance()
mihai.show_balance()
dumitru.show_balance()