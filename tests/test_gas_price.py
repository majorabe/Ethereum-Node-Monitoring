from web3 import Web3

w3 = Web3(Web3.HTTPProvider("http://localhost:8545"))

def test_gas_price():
    gas_price = w3.eth.gas_price
    print(f"⛽ Gas price actual: {gas_price} wei")

if __name__ == "__main__":
    test_gas_price()
