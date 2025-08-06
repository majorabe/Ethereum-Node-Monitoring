from web3 import Web3

def test_connection():
    w3 = Web3(Web3.HTTPProvider("http://localhost:8545"))

    assert w3.is_connected(), "❌ No se pudo conectar al nodo Geth"
    print("✅ Conectado al nodo Geth en Sepolia")
    print("Último número de bloque:", w3.eth.block_number)
