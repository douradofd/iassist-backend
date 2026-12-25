import pytest
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def detect(text):
    return client.post("/api/v1/intent/detect", json={"input": text})


@pytest.mark.parametrize(
    "text, intent",
    [
        ("Envie um PIX de 20 reais", "enviar_pix"),
        ("pix!", "enviar_pix"),
        ("Qual a cor deste pixel?", "desconhecido"),
        ("Me dá o resumo do dia", "resumo_dia"),
        ("Resumos de hoje", "resumo_dia"),
        ("", "desconhecido"),
    ],
)
def test_intent(text, intent):
    r = detect(text)
    assert r.status_code == 200
    assert r.json()["intent"] == intent


def test_pix_nao_afirma_envio():
    assert "nenhum Pix foi enviado" in detect("pix").json()["response"]


def test_texto_longo_e_recusado():
    assert detect("a" * 2001).status_code == 422


def test_cors_sem_credenciais():
    r = client.get("/health", headers={"Origin": "https://exemplo.com", "Cookie": "a=1"})
    assert r.status_code == 200
    assert r.headers["access-control-allow-origin"] == "*"
    assert "access-control-allow-credentials" not in r.headers
