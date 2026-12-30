import hashlib
import json
import time
import os

COIN_NAME = "DAGOBERT"
TICKER = "DGT"
MAX_SUPPLY = 21_000_000
BLOCK_REWARD = 10
DIFFICULTY = 4
CHAIN_FILE = "dagobert_chain.json"

def calculate_hash(block):
    data = json.dumps(block, sort_keys=True).encode()
    return hashlib.sha256(data).hexdigest()

def mine_block(index, previous_hash):
    block = {
        "index": index,
        "timestamp": time.time(),
        "previous_hash": previous_hash,
        "nonce": 0,
        "reward": BLOCK_REWARD
    }

    while True:
        block_hash = calculate_hash(block)
        if block_hash.startswith("0" * DIFFICULTY):
            block["hash"] = block_hash
            return block
        block["nonce"] += 1

def save_chain():
    with open(CHAIN_FILE, "w") as f:
        json.dump(blockchain, f, indent=4)

def load_chain():
    if os.path.exists(CHAIN_FILE):
        with open(CHAIN_FILE) as f:
            return json.load(f)
    return []

blockchain = load_chain()

if not blockchain:
    genesis = mine_block(0, "0")
    blockchain.append(genesis)
    save_chain()

print("DAGOBERT DGT TESTNET")
print("Blocks:", len(blockchain))
print("Latest block:", blockchain[-1]["hash"])
print("Mining next block...")

new_block = mine_block(
    len(blockchain),
    blockchain[-1]["hash"]
)

blockchain.append(new_block)
save_chain()

print("NEW BLOCK MINED!")
print("Block:", new_block["index"])
print("Hash:", new_block["hash"])
print("Saved to:", CHAIN_FILE)
