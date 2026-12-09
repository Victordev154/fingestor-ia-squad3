import os
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel, Field

load_dotenv()

app = FastAPI(title="FinGestor IA - Squad 3", version="0.1.0")


class LancamentoInput(BaseModel):
    descricao: str = Field(..., min_length=3, max_length=150)
    valor: float = Field(..., gt=0)
    tipo: str = Field(..., pattern="^(receita|despesa)$")


@app.get("/health")
def health_check():
    return {
        "ok": True,
        "service": "FinGestor IA",
        "model": os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
    }


@app.post("/lancamentos")
def criar_lancamento(payload: LancamentoInput):
    return {
        "ok": True,
        "data": {
            "descricao": payload.descricao.strip(),
            "valor": round(payload.valor, 2),
            "tipo": payload.tipo,
            "classificacao_ia": "pendente_validacao",
        },
    }
