import json

CONFIG = {
    "name": "DAGOBERT",
    "ticker": "DGT",
    "network": "public",
    "network_id": "dagobert-dgt-mainnet-1",
    "consensus": "pow",
    "hash_algorithm": "sha256",
    "version": "1.0.0"
}

with open("mainnet_config.json", "w") as f:
    json.dump(CONFIG, f, indent=4)

print("DAGOBERT DGT MAINNET CONFIG CREATED")
print(json.dumps(CONFIG, indent=4))
