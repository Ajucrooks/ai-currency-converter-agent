# AI-Powered Currency Converter

An AI-powered currency converter built using Python, FastAPI, Ollama and the Frankfurter Exchange Rates API.

Users can enter conversion requests in natural language, and the AI agent extracts the amount and currency details before retrieving exchange rates and calculating the conversion.

## Features

- Natural-language currency conversion requests
- AI-based information extraction using Llama 3.2
- Real-time exchange-rate retrieval through the Frankfurter API
- Currency validation and error handling
- Simple web interface built using FastAPI and Jinja2
- Automatic browser launch when starting the application

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Ollama | Runs the local AI model |
| Llama 3.2 (3B) | Extracts conversion details |
| FastAPI | Backend web framework |
| Frankfurter API | Exchange-rate data |
| Jinja2 | HTML template rendering |
| Pydantic | Input validation |

## How It Works

1. User enters a natural-language conversion request.
2. The AI agent identifies the amount, source currency and target currency.
3. The currency service validates the currencies.
4. The application retrieves the exchange rate from Frankfurter.
5. The conversion result is displayed in the browser.

## Example Requests

- Convert 100 USD to INR
- Convert 50 euros to yen
- Convert 2500 rupees to dollars

## Project Setup

### 1. Clone the repository

```bash
git clone https://github.com/Ajucrooks/ai-currency-converter-agent.git
cd currency-converter-agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows Command Prompt:

```cmd
venv\Scripts\activate.bat
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Install Ollama and download the model

Install Ollama, then execute:

```bash
ollama pull llama3.2:3b
```

Make sure Ollama is running locally.

### 6. Configure environment variables

Create a `.env` file in the project root:

```env
OLLAMA_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2:3b
EXCHANGE_API_URL=https://api.frankfurter.dev/v1
```

### 7. Run the application

```bash
python run.py
```

The application will start and automatically open in your default browser.

## Future Enhancements

- Conversion history
- Improved input validation
- Unit and integration tests
- Deployment to a cloud platform

## Disclaimer

Exchange rates are provided by the Frankfurter API. The application is intended for educational and demonstration purposes and is not a financial advisory tool.