class Block:
    def __init__(self, index, timestamp, data, previous_hash):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        return hashlib.sha256(f"{self.index}{self.timestamp}{self.data}{self.previous_hash}".encode()).hexdigest()


class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(0, "2022-01-01", "Genesis Block", "0")

    def get_latest_block(self):
        return self.chain[-1]

    def add_block(self, new_block):
        new_block.previous_hash = self.get_latest_block().hash
        new_block.hash = new_block.calculate_hash()
        self.chain.append(new_block)


import hashlib

# Blockchain yaratish
blockchain = Blockchain()

# Yangi blok qo'shish
blockchain.add_block(Block(1, "2022-01-02", "Blok 1", blockchain.get_latest_block().hash))
blockchain.add_block(Block(2, "2022-01-03", "Blok 2", blockchain.get_latest_block().hash))

# Blockchain ko'rsatish
for block in blockchain.chain:
    print(f"Index: {block.index}, Hash: {block.hash}")
```

Kodda Blockchain soddalashtirilgan modeli yaratilgan. Uning asosiy komponentlari Block va Blockchain. Block klassi blokning ma'lumotlarini saqlaydi, Blockchain klassi blockchainning ma'lumotlarini saqlaydi. Yangi blok qo'shish uchun add_block metodidan foydalaniladi. Blockchain ko'rsatish uchun for tsikli ishlatiladi.
