import os
import joblib
import pytest
import pandas as pd
from sklearn.metrics import accuracy_score, f1_score, roc_auc_score, recall_score

MODEL_PATH = os.path.join("model", "modelo_recompra_online_retail.joblib")
TEST_DATA_PATH = os.path.join("data", "test_dataset.csv")

FEATURE_COLUMNS = [
    "Recencia",
    "Frequencia",
    "ValorMonetario",
    "QtdItens",
    "VariedadeProdutos",
    "TicketMedio",
    "IsUK",
]

# Thresholds mínimos exigidos para aprovação do modelo
MIN_ACCURACY = 0.64
MIN_F1_SCORE = 0.58
MIN_ROC_AUC = 0.70
MIN_RECALL = 0.55


@pytest.fixture(scope="module")
def modelo():
    assert os.path.exists(MODEL_PATH), f"Arquivo do modelo não encontrado em: {MODEL_PATH}"
    return joblib.load(MODEL_PATH)


@pytest.fixture(scope="module")
def dados_teste():
    assert os.path.exists(TEST_DATA_PATH), f"Dataset de teste não encontrado em: {TEST_DATA_PATH}"
    df = pd.read_csv(TEST_DATA_PATH)
    X_test = df[FEATURE_COLUMNS]
    y_test = df["Recompra"]
    return X_test, y_test


def test_contrato_entrada_saida_modelo(modelo, dados_teste):
    X_test, _ = dados_teste
    amostra = X_test.iloc[:5]

    preds = modelo.predict(amostra)
    probas = modelo.predict_proba(amostra)

    assert len(preds) == 5
    assert set(preds).issubset({0, 1})
    assert probas.shape == (5, 2)
    assert ((probas >= 0.0) & (probas <= 1.0)).all()


def test_requisito_acuracia(modelo, dados_teste):
    X_test, y_test = dados_teste
    acc = accuracy_score(y_test, modelo.predict(X_test))
    assert acc >= MIN_ACCURACY, f"REPROVADO: Acurácia ({acc:.4f}) < mínimo ({MIN_ACCURACY:.4f})"


def test_requisito_f1_score(modelo, dados_teste):
    X_test, y_test = dados_teste
    f1 = f1_score(y_test, modelo.predict(X_test))
    assert f1 >= MIN_F1_SCORE, f"REPROVADO: F1-Score ({f1:.4f}) < mínimo ({MIN_F1_SCORE:.4f})"


def test_requisito_roc_auc(modelo, dados_teste):
    X_test, y_test = dados_teste
    auc = roc_auc_score(y_test, modelo.predict_proba(X_test)[:, 1])
    assert auc >= MIN_ROC_AUC, f"REPROVADO: ROC-AUC ({auc:.4f}) < mínimo ({MIN_ROC_AUC:.4f})"


def test_requisito_recall(modelo, dados_teste):
    X_test, y_test = dados_teste
    rec = recall_score(y_test, modelo.predict(X_test))
    assert rec >= MIN_RECALL, f"REPROVADO: Recall ({rec:.4f}) < mínimo ({MIN_RECALL:.4f})"
