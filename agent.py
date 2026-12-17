
import os
import json
import requests
import re

from decimal import Decimal
from dotenv import load_dotenv
from pydantic import BaseModel, ValidationError

from currency_service import (
    convert_currency,
    AgentError as CurrencyServiceError
)

load_dotenv()

OLLAMA_URL = os.getenv(
    "OLLAMA_URL",
    "http://localhost:11434"
)

OLLAMA_MODEL = os.getenv(
    "OLLAMA_MODEL",
    "llama3.2:3b"
)

MAX_ITERATIONS = 5

def has_explicit_numeric_amount(user_input):
    pattern = r"(?<![\w.])\d+(?:,\d{3})*(?:\.\d+)?(?![\w.])"
    return re.search(pattern, user_input) is not None

def get_explicit_numeric_amount(user_input):
    pattern = r"(?<![\w.])-?\d+(?:,\d{3})*(?:\.\d+)?(?![\w.])"

    match = re.search(pattern, user_input)

    if match:
        return Decimal(match.group().replace(",", ""))

    return None

CURRENCY_TERMS = [
    "USD", "INR", "EUR", "JPY", "GBP",
    "AUD", "CAD", "CNY", "SGD", "CHF",
    "dollar", "dollars",
    "rupee", "rupees",
    "yen",
    "euro", "euros",
    "pound", "pounds",
    "yuan",
    "franc", "francs"
]


def count_currency_mentions(user_input):
    matches = []

    for currency in CURRENCY_TERMS:
        pattern = rf"(?<!\w){re.escape(currency)}(?!\w)"

        if re.search(pattern, user_input, re.IGNORECASE):
            matches.append(currency)

    return len(matches)


class AgentError(Exception):
    pass


# Validate arguments received from the LLM
class ConversionToolArgs(BaseModel):
    amount: Decimal
    from_currency: str
    to_currency: str


# Define the tool available to the LLM
tools = [
    {
        "type": "function",
        "function": {
            "name": "convert_currency",
            "description": (
                "Convert an amount from one currency "
                "to another using the exchange rate service."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "amount": {
                        "type": "number",
                        "description": "Amount to convert"
                    },
                    "from_currency": {
                        "type": "string"
                    },
                    "to_currency": {
                        "type": "string"
                    }
                },
                "required": [
                    "amount",
                    "from_currency",
                    "to_currency"
                ]
            }
        }
    }
]


# Execute the tool requested by the LLM
def execute_tool(tool_name, arguments):

    if tool_name != "convert_currency":
        raise ValueError("Unknown tool requested.")

    validated_args = ConversionToolArgs.model_validate(
        arguments
    )

    return convert_currency(
        amount=validated_args.amount,
        from_currency=validated_args.from_currency,
        to_currency=validated_args.to_currency
    )


# Main agent workflow
def process_user_request(user_input: str):

    if not isinstance(user_input, str) or not user_input.strip():
        raise AgentError("Please enter a valid request.")

    amount = get_explicit_numeric_amount(user_input)

    if (
        re.search(r"\bconvert\b", user_input, re.IGNORECASE)
        and amount is not None
        and amount <= 0
    ):
        raise AgentError(
            "Please enter an amount greater than zero."
        )
    
    if (
        re.search(r"\bconvert\b", user_input, re.IGNORECASE)
        and has_explicit_numeric_amount(user_input)
        and count_currency_mentions(user_input) == 1
    ):
        raise AgentError(
            "Which target currency would you like to convert to?"
        )

    messages = [
        {
            "role": "system",
            "content": (
                "You are a currency conversion agent. "
                "Your ONLY purpose is currency conversion. "
                "Recognise incomplete currency conversion requests "
                "as valid currency conversion requests. "
                "If the user provides an amount and source currency "
                "but does not provide a target currency, ask for "
                "the target currency. "
                "If the user provides currencies but no amount, "
                "ask for the amount. "
                "Never assume missing information. "

                "If the user's request is not about currency "
                "conversion, do not call any tools. "

                "Do not answer general knowledge questions, "
                "mathematical questions, or unrelated requests. "

                "For requests outside currency conversion, "
                "respond only with: "
                "'I can only help with currency conversion requests.' "

                "Never provide answers to unrelated questions, "
                "even if you know the answer. "
                "Use the convert_currency tool for every "
                "requested target currency. "
                "If multiple target currencies are requested, "
                "make a separate tool call for each one. "
                "Never calculate exchange rates yourself. "
                "After receiving tool results, check whether "
                "the user's request has been completed. "

                "Always include every successful conversion "
                "in your final response. "

                "For each conversion, display the source amount, "
                "source currency, target currency, converted amount, "
                "exchange rate and rate date. "

                "If the user requests a comparison, compare the "
                "actual numerical converted amounts and clearly "
                "identify the highest one. "

                "Never omit successful conversion results when "
                "answering a multi-currency request. "

                "Never invent exchange rates or conversion results. "
                "If a tool call fails, do not invent its result."
                "Keep error responses short and specific. "

                "If a currency is reported as unsupported, "
                "clearly identify the unsupported currency. "

                "Do not ask the user to provide a target currency "
                "if the target currency was already provided. "

                "Do not suggest retrying with a different target "
                "currency when the source currency is unsupported. "

                "Never suggest that an invalid currency can be "
                "converted successfully. "
                "Never assume a missing conversion amount. "

                "If the user does not explicitly provide an amount, "
                "do not call the convert_currency tool. "

                "Instead, ask the user to provide the amount. "

                "Never use 1 as a default amount unless the user "
                "explicitly requests conversion of 1 unit. "
            )
        },
        {
            "role": "user",
            "content": user_input
        }
    ]

    # Store results independently of the LLM's final response
    conversions = []
    tool_errors = []

    for iteration in range(MAX_ITERATIONS):

        try:
            response = requests.post(
                f"{OLLAMA_URL}/api/chat",
                json={
                    "model": OLLAMA_MODEL,
                    "messages": messages,
                    "tools": tools,
                    "stream": False,
                    "options": {
                        "temperature": 0
                    }
                },
                timeout=120
            )

            response.raise_for_status()

            assistant_message = response.json()["message"]

        except requests.exceptions.Timeout:
            raise AgentError(
                "The AI model took too long to respond. Please try again."
            )

        except requests.exceptions.ConnectionError:
            raise AgentError(
                "Cannot connect to Ollama. Please make sure Ollama is running."
            )

        except requests.exceptions.RequestException:
            raise AgentError(
                "Unable to communicate with the AI model."
            )

        except (ValueError, KeyError, TypeError):
            raise AgentError(
                "The AI returned an invalid response. Please try again."
            )

        tool_calls = assistant_message.get("tool_calls", [])

        if tool_calls and not has_explicit_numeric_amount(user_input):
            raise AgentError(
                "Please specify the amount you want to convert."
            )

        # No more tools requested: the agent has finished
        if not tool_calls:

            summary = assistant_message.get("content", "")

            if not conversions:
                raise AgentError(
                    summary or
                    "I couldn't complete a currency conversion. "
                    "Please check your request."
                )

            return {
                "conversions": conversions,
                "tool_errors": tool_errors,
                "summary": summary,
                "iterations": iteration + 1
            }

        # Add the assistant's tool requests to conversation history
        messages.append(assistant_message)

        # Execute every requested tool
        for tool_call in tool_calls:

            function = tool_call["function"]

            tool_name = function["name"]
            arguments = function["arguments"]

            try:
                result = execute_tool(
                    tool_name,
                    arguments
                )

                conversions.append(result)

                tool_output = {
                    "success": True,
                    "result": result
                }

            except (
                CurrencyServiceError,
                ValidationError,
                ValueError
            ) as e:

                error_message = str(e)
                tool_errors.append(error_message)

                tool_output = {
                    "success": False,
                    "error": error_message
                }

            # Send the tool result back to the LLM
            messages.append({
                "role": "tool",
                "tool_name": tool_name,
                "content": json.dumps(tool_output)
            })

    raise AgentError(
        "The agent reached the maximum number of iterations "
        "without completing the request."
    )


if __name__ == "__main__":

    question = input(
        "\nEnter your currency conversion request: "
    )

    try:
        result = process_user_request(question)

        print("\nCONVERSION RESULTS")
        print("------------------")

        for conversion in result["conversions"]:
            print(
                f'{conversion["amount"]} '
                f'{conversion["from_currency"]} = '
                f'{conversion["converted_amount"]} '
                f'{conversion["to_currency"]}'
            )
            print(f'Exchange rate: {conversion["rate"]}')
            print(f'Rate date: {conversion["rate_date"]}')
            print()

        if result["tool_errors"]:
            print("Some conversions could not be completed:")
            for error in result["tool_errors"]:
                print("-", error)

        print("AGENT SUMMARY")
        print("-------------")
        print(result["summary"])

    except AgentError as e:
        print("\nAgent error:", e)
