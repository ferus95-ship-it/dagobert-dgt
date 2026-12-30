import json
import hashlib

CHAIN_FILE = "dagobert_chain.json"
DIFFICULTY = 4

def calculate_hash(block):
    data = {key: value for key, value in block.items() if key != "hash"}
    encoded = json.dumps(data, sort_keys=True).encode()
    return hashlib.sha256(encoded).hexdigest()

with open(CHAIN_FILE, "r") as file:
    blockchain = json.load(file)

valid = True

for i, block in enumerate(blockchain):
    if block["index"] != i:
        print(f"HIBA: Rossz blokkindex: {i}")
        valid = False
        break

    if block["hash"] != calculate_hash(block):
        print(f"HIBA: Megváltoztatott blokk: {i}")
        valid = False
        break

    if not block["hash"].startswith("0" * DIFFICULTY):
        print(f"HIBA: Érvénytelen bányászati hash: {i}")
        valid = False
        break

    if i > 0 and block["previous_hash"] != blockchain[i - 1]["hash"]:
        print(f"HIBA: Megszakadt lánckapcsolat: {i}")
        valid = False
        break

if valid:
    print("DAGOBERT CHAIN: VALID")
    print("Blokkok száma:", len(blockchain))
    print("Minden blokk ellenőrzése sikeres.")
