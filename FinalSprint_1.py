import re

COINS =  {
    "penny": 1,
    "pennies": 1,
    "nickel": 5,
    "nickels": 5,
    "dime": 10,
    "dimes": 10,
    "quarter": 25,
    "quarters": 25,
}

#Split on Comma
SEPERATE = re.compile(r"\s*,\s*(?:and\s+)?|\s+and\s+")

#Match to denomination
ITEM = re.compile(r"^(\d+)\s+([a-z]+)$")

#COIN DOLLAR function denomination
def coin_dollar(sentence: str) -> str:
    clean = sentence.strip().lower()
    if not clean:
        raise ValueError("Input cannot be empty.")
    
    total = 0 
    for part in SEPERATE.split(clean):
        part = part.strip()
        match = ITEM.match(part)
        if not match:
            raise ValueError(f"Could not parse '{part}'.")
            
        count = int(match.group(1))
        denom = match.group(2)
        if denom not in COINS:
            raise ValueError(f"Unknown coin denomination '{denom}'.")

        total += count * COINS[denom]
        
    dollars = total // 100
    cents = total % 100
    return f"${dollars}.{cents:02d}"
    
if __name__ == "__main__":
    user_input = input("Enter your coins: ")
    print(coin_dollar(user_input))
             
