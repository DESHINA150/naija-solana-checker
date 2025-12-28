import requests

def get_token_price(token="solana"):
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={token}&vs_currencies=usd"
    try:
        data = requests.get(url).json()
        return data[token]["usd"]
    except:
        return "Error – check token name or internet"

def get_sol_balance(address):
    url = "https://api.mainnet-beta.solana.com"
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "getBalance",
        "params": [address]
    }
    try:
        response = requests.post(url, json=payload).json()
        balance = response["result"]["value"] / 1000000000
        return balance
    except:
        return "Wrong address or no internet"

print("🇳🇬 Naija Solana Checker – Built with Termux on Tecno Phone! 🚀")
choice = input("Type 1 for Token Price, 2 for Wallet Balance: ")

if choice == "1":
    token = input("Type token name (solana, jupiter, bonk, raydium): ").lower()
    price = get_token_price(token)
    print(f"{token.upper()} price = ${price} USD")

elif choice == "2":
    addr = input("Paste Solana wallet address: ")
    balance = get_sol_balance(addr)
    print(f"Wallet get {balance} SOL")

else:
    print("Wrong choice – run again!")

