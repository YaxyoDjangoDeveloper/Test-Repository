import os
from pathlib import Path

""" Valyuta dasturi """

def load_env(env_path: str = ".env") -> None:
    """Load key=value pairs from a .env file into os.environ."""
    path = Path(env_path)
    if not path.exists():
        return

    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip())


def get_rates() -> dict[str, float]:
    """Read currency rates from environment variables."""
    return {
        "USD": float(os.getenv("USD_RATE")),
        "EUR": float(os.getenv("EUR_RATE")),
        "RUB": float(os.getenv("RUB_RATE")),
    }


def main() -> None:
    load_env()

    app_name = os.getenv("APP_NAME", "Valyuta Konvertori")
    author = os.getenv("AUTHOR", "Noma'lum")
    rates = get_rates()

    print("=" * 40)
    print(f"  {app_name}")
    print(f"  Muallif: {author}")
    print("=" * 40)

    while True:
        print("\nValyutani tanlang (UZS ga o'girish):")
        print(f"1. USD -> UZS (1 USD = {rates['USD']:,.0f} so'm)")
        print(f"2. EUR -> UZS (1 EUR = {rates['EUR']:,.0f} so'm)")
        print(f"3. RUB -> UZS (1 RUB = {rates['RUB']:,.0f} so'm)")
        print("0. Chiqish")

        choice = input("\nTanlovingiz (0-3): ").strip()
        if choice == "0":
            print("Dasturdan chiqildi. Xayr!")
            break

        currency_map = {"1": "USD", "2": "EUR", "3": "RUB"}
        currency = currency_map.get(choice)
        if not currency:
            print("Noto'g'ri tanlov. Qaytadan urinib ko'ring.")
            continue

        raw_amount = input(f"Miqdorni kiriting ({currency}): ").strip()
        try:
            amount = float(raw_amount)
            if amount < 0:
                print("Miqdor manfiy bo'lishi mumkin emas.")
                continue
        except ValueError:
            print("Iltimos, to'g'ri raqam kiriting.")
            continue

        result = amount * rates[currency]
        print(f"\nNatija: {amount:,.2f} {currency} = {result:,.2f} UZS")


if __name__ == "__main__":
    main()
