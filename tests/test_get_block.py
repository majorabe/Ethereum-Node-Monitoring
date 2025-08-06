from web3 import Web3

w3 = Web3(Web3.HTTPProvider("http://localhost:8545"))

def test_get_block_by_number():
    block_number = 0
    block = w3.eth.get_block(block_number)
    print(f"📦 Bloque {block_number}: {block}")

if __name__ == "__main__":
    test_get_block_by_number()
