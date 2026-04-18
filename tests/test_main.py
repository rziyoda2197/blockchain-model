import pytest
from blockchain import Blockchain, Block

def test_block_creation():
    block = Block(1, "Genesis Block", "0")
    assert block.index == 1
    assert block.previous_hash == "0"
    assert block.hash is not None

def test_blockchain_creation():
    blockchain = Blockchain()
    assert blockchain.chain == [blockchain.create_genesis_block()]
    assert blockchain.current_transactions == []

def test_add_transaction():
    blockchain = Blockchain()
    blockchain.add_transaction("Sender", "Recipient", 10)
    assert len(blockchain.current_transactions) == 1
    assert blockchain.current_transactions[0]["sender"] == "Sender"
    assert blockchain.current_transactions[0]["recipient"] == "Recipient"
    assert blockchain.current_transactions[0]["amount"] == 10

def test_mine_block():
    blockchain = Blockchain()
    blockchain.add_transaction("Sender", "Recipient", 10)
    blockchain.mine_block("Miner")
    assert len(blockchain.chain) == 2
    assert blockchain.chain[-1].index == 1
    assert blockchain.chain[-1].previous_hash == blockchain.chain[-2].hash
    assert blockchain.current_transactions == []

def test_is_valid():
    blockchain = Blockchain()
    blockchain.add_transaction("Sender", "Recipient", 10)
    blockchain.mine_block("Miner")
    assert blockchain.is_valid() is True

    # Tamper with the blockchain
    blockchain.chain[-1].transactions[0]["amount"] = 100
    assert blockchain.is_valid() is False
