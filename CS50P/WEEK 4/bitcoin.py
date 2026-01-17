import sys
import requests

# Check command-line argument
if len(sys.argv) != 2:
    sys.exit("Missing command-line argument")

# Convert argument to float
try:
    bitcoins = float(sys.argv[1])
except ValueError:
    sys.exit("Command-line argument is not a number")

url = "https://api.coincap.io/v2/assets/bitcoin"

try:
    response = requests.get(url)
    response.raise_for_status()

    data = response.json()
    price = float(data["data"]["priceUsd"])

    total_cost = bitcoins * price
    print(f"${total_cost:,.4f}")

except requests.RequestException:
    sys.exit("Error fetching Bitcoin price")
