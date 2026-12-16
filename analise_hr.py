import os
import warnings
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sys

# Configurações de exibição do Pandas
sys.stdout.reconfigure(encoding='utf-8')

# Silencia o aviso interno de compatibilidade entre versões antigas do Seaborn e Pandas
warnings.filterwarnings("ignore", message=".*use_inf_as_na.*", category=FutureWarning)

# Configuração visual dos gráficos
sns.set_theme(style="whitegrid")
os.makedirs("graficos", exist_ok=True)



def carregar_dados():
    """Carrega os arquivos CSV extraídos do FreeSQL."""
    df_cargos = pd.read_csv("dados/query_01.csv")
    df_regioes = pd.read_csv("dados/query_02.csv")

    # Padroniza nomes das colunas para maiúsculas (evita erros de case-sensitivity na exportação)
    df_cargos.columns = df_cargos.columns.str.strip().str.upper()
    df_regioes.columns = df_regioes.columns.str.strip().str.upper()

    return df_cargos, df_regioes


def exibir_estatisticas(df, coluna_valor="SALARY", grupo=None):
    """Calcula e exibe média, mediana, mínimo e máximo."""
    if grupo:
        stats = (
            df.groupby(grupo, dropna=False)[coluna_valor]
            .agg(
                Contagem="count",
                Media="mean",
                Mediana="median",
                Minimo="min",
                Maximo="max",
            )
            .round(2)
        )
        print(f"\n--- Estatísticas de Salário por {grupo} ---")
        print(stats.to_string())
        return stats
    else:
        stats = {
            "Contagem": df[coluna_valor].count(),
            "Média": round(df[coluna_valor].mean(), 2),
            "Mediana": round(df[coluna_valor].median(), 2),
            "Mínimo": round(df[coluna_valor].min(), 2),
            "Máximo": round(df[coluna_valor].max(), 2),
        }
        print("\n--- Estatísticas Gerais de Salário ---")
        for k, v in stats.items():
            print(f"{k}: {v}")
        return stats


def detectar_outliers(df, coluna_valor="SALARY"):
    """Identifica salários fora do padrão utilizando o método IQR (Intervalo Interquartil)."""
    q1 = df[coluna_valor].quantile(0.25)
    q3 = df[coluna_valor].quantile(0.75)
    iqr = q3 - q1
    limite_inferior = q1 - 1.5 * iqr
    limite_superior = q3 + 1.5 * iqr

    outliers = df[
        (df[coluna_valor] < limite_inferior) | (df[coluna_valor] > limite_superior)
    ]
    print(f"\n--- Análise de Outliers (Método IQR) ---")
    print(
        f"Q1: {q1:.2f} | Q3: {q3:.2f} | Limite Superior: {limite_superior:.2f}"
    )
    print(f"Total de registros fora do padrão: {len(outliers)}")
    if not outliers.empty:
        colunas_exibir = [
            c
            for c in ["FIRST_NAME", "LAST_NAME", "JOB_TITLE", "DEPARTMENT_NAME", "SALARY"]
            if c in outliers.columns
        ]
        print(outliers[colunas_exibir].to_string(index=False))
    return outliers


def gerar_graficos(df_cargos, df_regioes):
    """Gera Histograma e Boxplots exigidos na análise."""
    # 1. Histograma: Distribuição Geral de Salários
    plt.figure(figsize=(10, 5))
    sns.histplot(df_cargos["SALARY"].dropna(), bins=15, kde=True, color="#2b5c8f")
    plt.title("Distribuição Geral dos Salários (Histograma)", fontsize=13)
    plt.xlabel("Salário")
    plt.ylabel("Quantidade de Funcionários")
    plt.tight_layout()
    plt.savefig("graficos/01_histograma_salarios.png", dpi=300)
    plt.close()

    # 2. Boxplot: Salário por Departamento
    df_dept = df_cargos.copy()
    df_dept["DEPARTMENT_NAME"] = df_dept["DEPARTMENT_NAME"].fillna("Sem Departamento")
    plt.figure(figsize=(12, 6))
    sns.boxplot(
        data=df_dept,
        x="SALARY",
        y="DEPARTMENT_NAME",
        palette="viridis",
    )
    plt.title("Distribuição Salarial por Departamento (Boxplot)", fontsize=13)
    plt.xlabel("Salário")
    plt.ylabel("Departamento")
    plt.tight_layout()
    plt.savefig("graficos/02_boxplot_departamento.png", dpi=300)
    plt.close()

    # 3. Boxplot: Salário por Região
    df_reg = df_regioes.copy()
    df_reg["REGION_NAME"] = df_reg["REGION_NAME"].fillna("Sem Região")
    plt.figure(figsize=(10, 5))
    sns.boxplot(
        data=df_reg,
        x="REGION_NAME",
        y="SALARY",
        palette="Set2",
    )
    plt.title("Distribuição Salarial por Região Geográfica (Boxplot)", fontsize=13)
    plt.xlabel("Região")
    plt.ylabel("Salário")
    plt.tight_layout()
    plt.savefig("graficos/03_boxplot_regiao.png", dpi=300)
    plt.close()

    print("\nGráficos salvos com sucesso na pasta 'graficos/'.")

def main():
    print("=== INICIANDO ANÁLISE EXPLORATÓRIA DE DADOS (RH - FREESQL) ===")
    df_cargos, df_regioes = carregar_dados()

    print(f"\nRegistros carregados (Query 1 - Cargos/Deptos): {len(df_cargos)}")
    print(f"Registros carregados (Query 2 - Regiões): {len(df_regioes)}")

    # Estatísticas descritivas
    exibir_estatisticas(df_cargos, "SALARY")
    exibir_estatisticas(df_cargos, "SALARY", grupo="DEPARTMENT_NAME")
    exibir_estatisticas(df_cargos, "SALARY", grupo="JOB_TITLE")
    exibir_estatisticas(df_regioes, "SALARY", grupo="REGION_NAME")

    # Detecção de outliers
    detectar_outliers(df_cargos, "SALARY")

    # Geração das visualizações
    gerar_graficos(df_cargos, df_regioes)


if __name__ == "__main__":
    main()
