from web3 import Web3

def test_account_balance():
    w3 = Web3(Web3.HTTPProvider("http://localhost:8545"))
    address = w3.eth.accounts[0] if w3.eth.accounts else "0x0000000000000000000000000000000000000000"
    balance = w3.eth.get_balance(address)
    assert isinstance(balance, int)
