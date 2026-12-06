Currency Converter Agent – Project Progress
Project objective

Build a simple AI-powered currency converter using Python and open-source LLMs.

Development environment
Operating system: Windows
IDE: Visual Studio Code
Python: Installed
Virtual environment: venv
Terminal: VS Code Command Prompt
LLM runtime: Ollama
Model: Llama 3.2 3B
Exchange rate API: Frankfurter
Web framework: FastAPI
Completed work
Step 1: Environment setup
Installed Ollama.
Downloaded llama3.2:3b.
Tested Ollama successfully.
Created Python virtual environment.
Activated using venv\Scripts\activate.bat.
Step 2: Dependencies

Created requirements.txt with:

requests
python-dotenv
pydantic
fastapi
uvicorn
jinja2
python-multipart

Installed dependencies successfully.

Step 3: Ollama integration

Created test_ollama.py. Successfully tested Python communication with Ollama.

Step 4: AI agent

Created agent.py. Implemented:

LLM request extraction.
Structured JSON output using Pydantic.
Currency amount extraction.
Source and target currency extraction.
Out-of-scope detection.
Error handling.

Tested successfully with:

100 USD to INR
50 euros to yen
200 dollars to Indian rupees
Out-of-scope question.
Step 5: Currency API integration

Created currency_service.py. Implemented:

Frankfurter API integration.
Supported currency retrieval.
Currency aliases.
Currency validation.
Latest exchange rate retrieval.
Python Decimal-based conversion.
API error handling.

Created .env: OLLAMA_URL=http://localhost:11434 OLLAMA_MODEL=llama3.2:3b EXCHANGE_API_URL=https://api.frankfurter.dev/v1

Created .gitignore in the main project directory.

Current project structure

currency-converter-agent/

venv/
agent.py
currency_service.py
test_ollama.py
requirements.txt
.env
.gitignore
Remaining work
Complete testing of currency_service.py:
USD to INR
EUR to JPY
ABC to USD (unsupported currency)
Connect agent.py with currency_service.py.
Build FastAPI application in app.py.
Create templates/index.html.
Create run.py for one-command startup.
Test all acceptance criteria.
Initialize Git and push the project to GitHub.
Important instructions for the next session

Continue guiding me step by step.

Do not repeat completed steps. Focus mainly on Python code and explain each file. Test each component before proceeding to the next. Keep the project simple enough for a 1–2 hour beginner-level implementation.

Next task: Verify currency_service.py and then connect it to agent.py.