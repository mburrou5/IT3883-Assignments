import re
COINS = {
    "penny": 1,
    "pennies": 1,
    "nickel": 5,
    "nickels": 5,
    "dime": 10,
    "dimes": 10,
    "quarter": 25,
    "quarters": 25,
}


TOKEN_PATTERN = re.compile(r"\s*(\d+)\s+([a-z]+)\s*(?:,?\s*(?:and\s+)?|$)")
def coin_dollar(sentence: str) -> str:
    clean = sentence.strip().lower()
    if not clean:
        raise ValueError("Input cannot be empty.")

    total_cents = 0
    pos = 0
    length = len(clean)

    while pos < length:
        match = TOKEN_PATTERN.match(clean, pos)
        if not match:
            raise ValueError(f"Could not parse near: '{clean[pos:]}'")

        count = int(match.group(1))
        denom = match.group(2)

        value = COINS.get(denom)
        if value is None:
            raise ValueError(f"Unknown coin denomination: '{denom}'")

        total_cents += count * value
        pos = match.end()

    dollars, cents = divmod(total_cents, 100)
    return f"${dollars}.{cents:02d}"

if __name__ == "__main__":
    user_input = input("Enter your coins: ")
    print(coin_dollar(user_input))
