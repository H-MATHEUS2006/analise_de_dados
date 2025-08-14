"""
Simulação de Fundos de Investimento
-----------------------------------
Este script simula dados fictícios de fundos de investimento, calcula rentabilidade diária
e acumulada, e salva os resultados em um banco SQLite e em um arquivo CSV.
"""

import pandas as pd
import sqlite3
import random
from datetime import datetime, timedelta

# ----------------------
# 1. Configurações
# ----------------------
FUNDOS = [
    "Fundo Alfa Renda Fixa", "Fundo Beta Multimercado", "Fundo Gama Ações",
    "Fundo Delta Cambial", "Fundo Épsilon Crédito Privado", "Fundo Zeta Infraestrutura",
    "Fundo Ômega Small Caps", "Fundo Sigma Previdência", "Fundo Lambda ESG", "Fundo Kappa Dividendos"
]

TIPOS = [
    "Renda Fixa", "Multimercado", "Ações", "Cambial", "Crédito Privado",
    "Infraestrutura", "Small Caps", "Previdência", "ESG", "Dividendos"
]

DIAS = 30
CAMINHO_BANCO = "fundos.db"
CAMINHO_CSV = "fundos.csv"


# ----------------------
# 2. Funções
# ----------------------
def gerar_dados_fundos():
    """Gera dados simulados para os fundos de investimento."""
    dados = []
    data_inicio = datetime.today() - timedelta(days=DIAS - 1)

    for i, fundo in enumerate(FUNDOS):
        patrimonio = random.uniform(50_000_000, 500_000_000)  # entre 50M e 500M
        for d in range(DIAS):
            data = data_inicio + timedelta(days=d)
            rentabilidade = round(random.uniform(-0.005, 0.005), 4)  # entre -0,5% e 0,5%
            dados.append([
                fundo,
                TIPOS[i],
                patrimonio,
                rentabilidade,
                data.strftime("%Y-%m-%d")
            ])

    return pd.DataFrame(dados, columns=[
        "nome_fundo", "tipo", "patrimonio_liquido", "rentabilidade_diaria", "data"
    ])


def calcular_retorno_acumulado(df):
    """Adiciona coluna de retorno acumulado ao DataFrame."""
    df["retorno_acumulado"] = df.groupby("nome_fundo")["rentabilidade_diaria"].cumsum()
    return df


def salvar_sqlite(df, caminho_banco):
    """Salva DataFrame no banco SQLite."""
    with sqlite3.connect(caminho_banco) as con:
        df.to_sql("fundos_investimento", con, if_exists="replace", index=False)


def salvar_csv(df, caminho_csv):
    """Salva DataFrame em CSV."""
    df.to_csv(caminho_csv, index=False)


def main():
    """Executa o fluxo completo do projeto."""
    print("Gerando dados simulados...")
    df_fundos = gerar_dados_fundos()

    print("Calculando retorno acumulado...")
    df_fundos = calcular_retorno_acumulado(df_fundos)

    print("Salvando arquivos...")
    salvar_sqlite(df_fundos, CAMINHO_BANCO)
    salvar_csv(df_fundos, CAMINHO_CSV)

    print("\nProcesso concluído com sucesso!")
    print(f"- Banco de dados SQLite: {CAMINHO_BANCO}")
    print(f"- Arquivo CSV: {CAMINHO_CSV}\n")

    print("--- Pré-visualização dos dados ---")
    print(df_fundos.head())
    print(df_fundos.info())


if __name__ == "__main__":
    main()
