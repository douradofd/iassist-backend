# iassist-backend

API de demonstração que reconhece a intenção de um texto. As respostas são fixas: ela não envia Pix nem lê agenda.

- `GET /health`: diz se está no ar.
- `POST /api/v1/intent/detect` com `{"input": "texto"}`: devolve `intent` (`enviar_pix`, `resumo_dia` ou `desconhecido`) e `response`. O texto tem limite de 2000 caracteres.

```bash
pip install -r requirements-dev.txt
uvicorn main:app --reload     # servidor local, porta 8000
python -m pytest              # testes
```

O `render.yaml` descreve a publicação no Render.
