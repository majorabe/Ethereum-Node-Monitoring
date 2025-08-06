from web3 import Web3

def test_chain_id():
    w3 = Web3(Web3.HTTPProvider("http://localhost:8545"))
    chain_id = w3.eth.chain_id
    assert chain_id == 11155111  # Sepolia chain ID
