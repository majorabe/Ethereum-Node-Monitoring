from web3 import Web3

def test_transaction_count():
    w3 = Web3(Web3.HTTPProvider("http://localhost:8545"))
    latest_block = w3.eth.block_number
    tx_count = w3.eth.get_block_transaction_count(latest_block)
    assert isinstance(tx_count, int)
