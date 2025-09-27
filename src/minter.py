import random

class NFT:
    def __init__(self, name):
        self.name = name
        self.token_id = random.randint(1000, 9999)

def mint_nft(name):
    nft = NFT(name)
    print(f"Minted NFT: {nft.name} with Token ID: {nft.token_id}")
    return nft

if __name__ == "__main__":
    mint_nft("Demo NFT")
