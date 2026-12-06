
import os
import requests

from decimal import Decimal, InvalidOperation
from dotenv import load_dotenv


load_dotenv()

# Frankfurter API configuration
API_URL = os.getenv(
    "EXCHANGE_API_URL",
    "https://api.frankfurter.dev/v1"
)


# Custom exception for readable application errors
class AgentError(Exception):
    pass


# Common currency names and aliases
CURRENCY_ALIASES = {
    "dollar": "USD",
    "dollars": "USD",
    "us dollar": "USD",
    "us dollars": "USD",
    "american dollar": "USD",

    "rupee": "INR",
    "rupees": "INR",
    "indian rupee": "INR",
    "indian rupees": "INR",

    "euro": "EUR",
    "euros": "EUR",

    "yen": "JPY",
    "japanese yen": "JPY",

    "pound": "GBP",
    "pounds": "GBP",
    "british pound": "GBP",
    "british pounds": "GBP",

    "australian dollar": "AUD",
    "australian dollars": "AUD",

    "canadian dollar": "CAD",
    "canadian dollars": "CAD",

    "yuan": "CNY",
    "renminbi": "CNY",

    "singapore dollar": "SGD",
    "singapore dollars": "SGD",

    "swiss franc": "CHF",
    "swiss francs": "CHF"
}


def get_supported_currencies():

    try:
        response = requests.get(
            f"{API_URL}/currencies",
            timeout=15
        )

        response.raise_for_status()

        currencies = response.json()

        if not isinstance(currencies, dict):
            raise AgentError(
                "Unexpected currency list from exchange rate API."
            )

        return currencies

    except requests.exceptions.Timeout:
        raise AgentError(
            "Currency service timed out. Please try again."
        )

    except requests.exceptions.RequestException:
        raise AgentError(
            "Unable to connect to the exchange rate service."
        )

    except requests.exceptions.JSONDecodeError:
        raise AgentError(
            "Invalid response from currency service."
    )


def resolve_currency(currency, supported):

    currency = currency.strip()

    if not currency:
        raise AgentError("Currency cannot be empty.")

    normalized = currency.casefold()

    # Step 1: Check common currency aliases
    code = CURRENCY_ALIASES.get(normalized)

    if code:
        if code in supported:
            return code

        raise AgentError(
            f"Currency '{currency}' is not supported."
        )

    # Step 2: Check currency code
    code = currency.upper()

    if code in supported:
        return code

    # Step 3: Check full currency name
    for currency_code, currency_name in supported.items():

        if currency_name.casefold() == normalized:
            return currency_code

    # Step 4: Currency not found
    raise AgentError(
        f"Currency '{currency}' is not supported."
    )


def convert_currency(amount, from_currency, to_currency):

    # Validate amount
    try:
        amount = Decimal(str(amount))

        if not amount.is_finite() or amount <= 0:
            raise AgentError(
                "Please enter a valid positive amount."
            )

    except (InvalidOperation, ValueError):
        raise AgentError("Invalid amount.")

    # Step 1: Get supported currencies
    supported = get_supported_currencies()

    # Step 2: Resolve currency names to ISO codes
    source = resolve_currency(
        from_currency,
        supported
    )

    target = resolve_currency(
        to_currency,
        supported
    )

    if source == target:
        return {
            "amount": str(amount),
            "from_currency": source,
            "to_currency": target,
            "rate": "1",
            "converted_amount": str(amount),
            "rate_date": "Not applicable"
        }

    # Step 3: Fetch latest exchange rate
    try:

        response = requests.get(
            f"{API_URL}/latest",
            params={
                "base": source,
                "symbols": target
            },
            timeout=15
        )

        response.raise_for_status()

        data = response.json()

        rate = Decimal(
            str(data["rates"][target])
        )

        rate_date = data["date"]

        if not rate.is_finite() or rate <= 0:
            raise AgentError(
                "Invalid exchange rate received."
            )

    except requests.exceptions.Timeout:
        raise AgentError(
            "Exchange rate API timed out. Please try again."
        )

    except requests.exceptions.RequestException:
        raise AgentError(
            "Unable to retrieve the latest exchange rate."
        )

    except (KeyError, TypeError, ValueError, InvalidOperation):
        raise AgentError(
            "Invalid response received from the exchange rate API."
        )

    # Step 4: Calculate conversion in Python
    converted_amount = amount * rate

    # Step 5: Return structured result
    return {
        "amount": str(amount),
        "from_currency": source,
        "to_currency": target,
        "rate": str(rate),
        "converted_amount": str(converted_amount),
        "rate_date": rate_date
    }


# Test currency service independently

if __name__ == "__main__":

    test_cases = [
        (50, "EUR", "JPY"),
        (100, "ABC", "USD"),
        (100, "USD", "USD")
    ]

    for amount, source, target in test_cases:

        print("\n---------------------------")
        print(f"Testing: {amount} {source} to {target}")

        try:
            result = convert_currency(
                amount,
                source,
                target
            )

            print("SUCCESS")
            print(result)

        except AgentError as e:
            print("FAILED:", e)

