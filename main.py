import re

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="iassist-backend")

# Qualquer site pode chamar, sem cookies: a API não tem sessão.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

# Palavra inteira: "pixel" não é Pix.
PIX = re.compile(r"\bpix\b", re.IGNORECASE)
RESUMO = re.compile(r"\bresumos?\b", re.IGNORECASE)


class TextInput(BaseModel):
    input: str = Field(max_length=2000)


@app.get("/health")
def health():
    return {"status": "ok"}


# As respostas são fixas, de demonstração. Nada aqui move dinheiro nem lê agenda,
# e o texto precisa dizer isso.
@app.post("/api/v1/intent/detect")
def detect_intent(text: TextInput):
    if PIX.search(text.input):
        return {"intent": "enviar_pix", "response": "Demonstração: nenhum Pix foi enviado."}
    if RESUMO.search(text.input):
        return {"intent": "resumo_dia", "response": "Demonstração: a agenda ainda não está ligada."}
    return {"intent": "desconhecido", "response": "Desculpe, não entendi seu comando."}
