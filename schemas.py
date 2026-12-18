from typing import List, Optional
from pydantic import BaseModel, Field


class ClienteInputSchema(BaseModel):
    Recencia: int = Field(..., ge=0, description="Dias desde a última compra", example=15)
    Frequencia: int = Field(..., ge=1, description="Número de pedidos realizados", example=4)
    ValorMonetario: float = Field(..., gt=0, description="Valor total gasto (£)", example=850.00)
    QtdItens: int = Field(..., ge=1, description="Quantidade total de itens comprados", example=120)
    VariedadeProdutos: int = Field(..., ge=1, description="Quantidade de produtos distintos", example=25)
    IsUK: int = Field(..., ge=0, le=1, description="1 se Reino Unido, 0 caso contrário", example=1)
    TicketMedio: Optional[float] = Field(None, gt=0, description="Calculado automaticamente se omitido")


class PredicaoOutputSchema(BaseModel):
    id: int
    classe_prevista: int
    rotulo: str
    probabilidade_recompra: float
    ticket_medio_calculado: float


class ItemHistoricoSchema(BaseModel):
    id: int
    recencia: int
    frequencia: int
    valor_monetario: float
    classe_prevista: int
    probabilidade_recompra: float


class HistoricoOutputSchema(BaseModel):
    predicoes: List[ItemHistoricoSchema]


class HealthOutputSchema(BaseModel):
    status: str
    porta: int


class ErroSchema(BaseModel):
    erro: str
