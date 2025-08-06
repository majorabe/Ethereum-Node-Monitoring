from web3 import Web3

w3 = Web3(Web3.HTTPProvider("http://localhost:8545"))

def test_peer_count():
    peers = w3.net.peer_count
    print(f"🌐 Número de peers conectados: {peers}")

if __name__ == "__main__":
    test_peer_count()
