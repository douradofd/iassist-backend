from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Habilitar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TextInput(BaseModel):
    input: str

@app.post("/api/v1/intent/detect")
def detect_intent(text: TextInput):
    if "pix" in text.input.lower():
        return {"intent": "enviar_pix", "response": "Pix de R$20 enviado para Felipe com sucesso."}
    elif "resumo" in text.input.lower():
        return {"intent": "resumo_dia", "response": "Hoje você tem reunião às 9h e um almoço às 13h."}
    else:
        return {"intent": "desconhecido", "response": "Desculpe, não entendi seu comando."}