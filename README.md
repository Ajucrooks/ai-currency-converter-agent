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

## Running the Application Locally

Follow these steps to run the AI-Powered Currency Converter on your computer.

### Prerequisites

Install the following software before starting:

- [Python 3.10 or later](https://www.python.org/downloads/)
- [Git](https://git-scm.com/downloads)
- [Ollama](https://ollama.com/download)

You will also need an internet connection.

### 1. Clone the repository

Open your terminal and run:

```bash
git clone https://github.com/Ajucrooks/ai-currency-converter-agent.git
```

Navigate into the project directory:

```bash
cd ai-currency-converter-agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate the environment.

**Windows (Command Prompt):**

```cmd
venv\Scripts\activate.bat
```

**Windows (PowerShell):**

```powershell
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create your local `.env` file from the example:

**Windows:**

```cmd
copy .env.example .env
```

**macOS / Linux:**

```bash
cp .env.example .env
```

The default configuration is:

```env
OLLAMA_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2:3b
EXCHANGE_API_URL=https://api.frankfurter.dev/v1
```

### 5. Download the Ollama model

Make sure Ollama is installed and running.

Download the model:

```bash
ollama pull llama3.2:3b
```

### 6. Start the application

Run:

```bash
python run.py
```

The application starts its local FastAPI server and automatically opens your default browser.

If the browser does not open automatically, visit:

http://127.0.0.1:8000/

### Stopping the application

Return to the terminal and press `Ctrl + C`.

### Troubleshooting

- **Cannot connect to Ollama:** Make sure Ollama is installed and running.
- **Model not found:** Run `ollama pull llama3.2:3b`.
- **Port already in use:** Make sure another application is not using port 8000.
- **Missing Python packages:** Activate your virtual environment and run `pip install -r requirements.txt` again.

**Note:** The application runs locally on your computer. It is not automatically deployed as a public website. Each developer needs their own Python environment and Ollama installation.


## Disclaimer

Exchange rates are provided by the Frankfurter API. The application is intended for educational and demonstration purposes and is not a financial advisory tool.