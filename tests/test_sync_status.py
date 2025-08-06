from web3 import Web3

w3 = Web3(Web3.HTTPProvider("http://localhost:8545"))

def test_sync_status():
    sync_status = w3.eth.syncing
    if sync_status:
        print("🔄 Nodo en proceso de sincronización:", sync_status)
    else:
        print("✅ Nodo está completamente sincronizado")

if __name__ == "__main__":
    test_sync_status()
