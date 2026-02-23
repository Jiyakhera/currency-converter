import requests

def convert_currency(amount, from_currency, to_currency):
    url = f"https://api.exchangerate-api.com/v4/latest/{from_currency}"
    response = requests.get(url)
    data = response.json()
    
    rate = data["rates"][to_currency]
    return amount * rate

amount = float(input("Enter amount: "))
from_currency = input("From currency (USD, INR, EUR): ").upper()
to_currency = input("To currency: ").upper()

result = convert_currency(amount, from_currency, to_currency)
print(f"Converted Amount: {result:.2f}")