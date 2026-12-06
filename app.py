
from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from agent import process_user_request, AgentError

app = FastAPI(
    title="Currency Converter Agent",
    description="AI-powered currency converter using Ollama",
    version="1.0.0"
)

templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "result": None,
            "error": None,
            "user_input": ""
        }
    )


@app.post("/", response_class=HTMLResponse)
async def convert(request: Request, user_input: str = Form(...)):
    try:
        result = process_user_request(user_input)

        return templates.TemplateResponse(
            request=request,
            name="index.html",
            context={
                "result": result,
                "error": None,
                "user_input": user_input
            }
        )

    except AgentError as e:
        return templates.TemplateResponse(
            request=request,
            name="index.html",
            context={
                "result": None,
                "error": str(e),
                "user_input": user_input
            }
        )
