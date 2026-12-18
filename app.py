import os
import joblib
import pandas as pd
from flask import redirect
from flask_cors import CORS
from flask_openapi3 import OpenAPI, Info, Tag

from database import SessionLocal, PredicaoCliente, init_db
from schemas import (
    ClienteInputSchema,
    PredicaoOutputSchema,
    ItemHistoricoSchema,
    HealthOutputSchema,
    ErroSchema,
)

# Metadados exibidos no topo da página do Swagger
info = Info(
    title="API de Previsão de Recompra - Online Retail",
    version="1.0.0",
    description="API REST para predição de recompra de clientes com modelo de Machine Learning embarcado.",
)

# Por padrão, o flask-openapi3 disponibiliza o Swagger em /openapi/swagger (e o painel em /openapi/)
app = OpenAPI(__name__, info=info)
CORS(app, resources={r"/api/*": {"origins": "*"}})

# Inicializa o banco SQLite via SQLAlchemy
init_db()

# Carrega o modelo embarcado
MODEL_PATH = os.path.join("model", "modelo_recompra_online_retail.joblib")
modelo_ml = joblib.load(MODEL_PATH)

FEATURE_COLUMNS = [
    "Recencia",
    "Frequencia",
    "ValorMonetario",
    "QtdItens",
    "VariedadeProdutos",
    "TicketMedio",
    "IsUK",
]

# Tags de agrupamento no Swagger UI
home_tag = Tag(name="Documentação", description="Redirecionamento para o Swagger UI")
status_tag = Tag(name="Status", description="Verificação de disponibilidade da API")
predicao_tag = Tag(name="Predição", description="Inferência de recompra e histórico")


@app.get("/", tags=[home_tag], doc_ui=False)
def home():
    """Redireciona a raiz diretamente para a interface do Swagger."""
    return redirect("/openapi/swagger")


@app.get(
    "/api/health",
    tags=[status_tag],
    responses={200: HealthOutputSchema},
)
def health_check():
    """Verifica se a API está online."""
    return {"status": "online", "porta": 4000}, 200


@app.post(
    "/api/predict",
    tags=[predicao_tag],
    responses={200: PredicaoOutputSchema, 400: ErroSchema},
)
def predict(body: ClienteInputSchema):
    """Realiza a predição de recompra com base nos dados RFM do cliente."""
    ticket_medio = body.TicketMedio or (body.ValorMonetario / body.Frequencia)

    entrada_df = pd.DataFrame([{
        "Recencia": body.Recencia,
        "Frequencia": body.Frequencia,
        "ValorMonetario": body.ValorMonetario,
        "QtdItens": body.QtdItens,
        "VariedadeProdutos": body.VariedadeProdutos,
        "TicketMedio": ticket_medio,
        "IsUK": body.IsUK,
    }])[FEATURE_COLUMNS]

    classe_prevista = int(modelo_ml.predict(entrada_df)[0])
    probabilidade = float(modelo_ml.predict_proba(entrada_df)[0][1])

    db = SessionLocal()
    try:
        registro = PredicaoCliente(
            recencia=body.Recencia,
            frequencia=body.Frequencia,
            valor_monetario=body.ValorMonetario,
            qtd_itens=body.QtdItens,
            variedade_produtos=body.VariedadeProdutos,
            ticket_medio=ticket_medio,
            is_uk=body.IsUK,
            classe_prevista=classe_prevista,
            probabilidade_recompra=probabilidade,
        )
        db.add(registro)
        db.commit()
        db.refresh(registro)
        registro_id = registro.id
    finally:
        db.close()

    return {
        "id": registro_id,
        "classe_prevista": classe_prevista,
        "rotulo": "Recompra (1)" if classe_prevista == 1 else "Não Recompra (0)",
        "probabilidade_recompra": round(probabilidade * 100, 2),
        "ticket_medio_calculado": round(ticket_medio, 2),
    }, 200


@app.get(
    "/api/historico",
    tags=[predicao_tag],
    responses={200: ItemHistoricoSchema},
)
def historico():
    """Retorna as últimas 10 predições registradas no banco de dados."""
    db = SessionLocal()
    try:
        registros = (
            db.query(PredicaoCliente)
            .order_by(PredicaoCliente.id.desc())
            .limit(10)
            .all()
        )
        return [
            {
                "id": r.id,
                "recencia": r.recencia,
                "frequencia": r.frequencia,
                "valor_monetario": round(r.valor_monetario, 2),
                "classe_prevista": r.classe_prevista,
                "probabilidade_recompra": round(r.probabilidade_recompra * 100, 2),
            }
            for r in registros
        ], 200
    finally:
        db.close()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=4000, debug=True)
