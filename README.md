# Análise Exploratória de Dados de Recursos Humanos (Esquema HR - FreeSQL)

## **Aluno:** Erico Couto Jr

## **Turma:** Visualização de Dados e Business Intelligence [T4] — Módulo 1 (Semana 13)

## git push origin main

## 1. Objetivo do Projeto

Realizar a extração, organização e Análise Exploratória de Dados (EDA) da base de Recursos Humanos (`HR`) disponível no ambiente **FreeSQL**. O projeto busca responder a demandas de negócio da área de RH referentes à distribuição salarial, comparação entre cargos e departamentos, identificação de valores atípicos (_outliers_) e padrões de remuneração por localização geográfica.

---

## 2. Fluxo do Processo (Pipeline de Dados)

```mermaid
flowchart LR
    A[Banco FreeSQL<br>Esquema HR] --> B[Consultas SQL<br>LEFT JOIN + WHERE]
    B --> C[Exportação CSV<br>query_01.csv & query_02.csv]
    C --> D[Script Python<br>Pandas + Seaborn]
    D --> E[Estatística Descritiva<br>Média, Mediana, Min, Max, Outliers]
    D --> F[Visualizações<br>Histograma & Boxplots]
    E & F --> G[Documentação & Insights<br>README.md + GitHub]
```

---

## 3. Estrutura e Relacionamento das Tabelas (Esquema HR)

Para construir as análises, foram utilizadas cinco tabelas principais do esquema `HR`:

- **`HR.EMPLOYEES`**: Tabela central contendo dados cadastrais, cargo (`JOB_ID`), departamento (`DEPARTMENT_ID`) e remuneração (`SALARY`) dos colaboradores.
- **`HR.DEPARTMENTS`**: Contém os nomes dos departamentos (`DEPARTMENT_NAME`) e o vínculo com sua localização (`LOCATION_ID`).
- **`HR.JOBS`**: Apresenta a descrição dos cargos (`JOB_TITLE`) e as faixas salariais previstas (`MIN_SALARY` e `MAX_SALARY`).
- **`HR.LOCATIONS`**: Armazena cidades (`CITY`), estados/províncias (`STATE_PROVINCE`) e o código do país (`COUNTRY_ID`).
- **`HR.COUNTRIES` e `HR.REGIONS`**: Relacionam os países (`COUNTRY_NAME`) às suas respectivas macrorregiões globais (`REGION_NAME`).

### Diagrama de Conexões das Tabelas (MER)

```mermaid
erDiagram
    EMPLOYEES {
        int EMPLOYEE_ID PK
        string FIRST_NAME
        string LAST_NAME
        float SALARY
        string JOB_ID FK
        int DEPARTMENT_ID FK
    }
    JOBS {
        string JOB_ID PK
        string JOB_TITLE
        float MIN_SALARY
        float MAX_SALARY
    }
    DEPARTMENTS {
        int DEPARTMENT_ID PK
        string DEPARTMENT_NAME
        int LOCATION_ID FK
    }
    LOCATIONS {
        int LOCATION_ID PK
        string CITY
        string STATE_PROVINCE
        string COUNTRY_ID FK
    }
    COUNTRIES {
        string COUNTRY_ID PK
        string COUNTRY_NAME
        int REGION_ID FK
    }
    REGIONS {
        int REGION_ID PK
        string REGION_NAME
    }

    EMPLOYEES }o--|| JOBS : "JOB_ID"
    EMPLOYEES }o--|| DEPARTMENTS : "DEPARTMENT_ID"
    DEPARTMENTS }o--|| LOCATIONS : "LOCATION_ID"
    LOCATIONS }o--|| COUNTRIES : "COUNTRY_ID"
    COUNTRIES }o--|| REGIONS : "REGION_ID"
```

---

## 4. Resumo das Consultas SQL

1. **`sql/query_01.sql` (Salário por Departamento e Cargo):**  
   Parte da tabela `HR.EMPLOYEES` aplicando `LEFT JOIN` com `HR.DEPARTMENTS` e `HR.JOBS`. O uso do `LEFT JOIN` garante que nenhum funcionário seja descartado da análise caso não possua departamento vinculado. Aplica filtro `WHERE e.SALARY > 0`.
2. **`sql/query_02.sql` (Funcionários por Região e Localização):**  
   Relaciona `HR.EMPLOYEES` em cadeia via `LEFT JOIN` com `HR.DEPARTMENTS`, `HR.LOCATIONS`, `HR.COUNTRIES` e `HR.REGIONS` para mapear a distribuição geográfica da folha salarial. Aplica filtro `WHERE e.SALARY IS NOT NULL`.

---

## 5. Explicação da Análise em Python e Como Executar

O script `analise_hr.py` realiza:

1. Leitura e padronização dos arquivos `dados/query_01.csv` e `dados/query_02.csv`.
2. Cálculo de estatísticas descritivas (contagem, média, mediana, valor mínimo e valor máximo) no escopo geral, por departamento, por cargo e por região.
3. Identificação estatística de _outliers_ pelo método do Intervalo Interquartil (IQR).
4. Geração de três gráficos salvos na pasta `graficos/`:
   - `01_histograma_salarios.png`: Distribuição de frequência dos salários.
   - `02_boxplot_departamento.png`: Comparação de dispersão, medianas e _outliers_ por departamento.
   - `03_boxplot_regiao.png`: Comparação salarial entre regiões geográficas.

### Pré-requisitos e Execução

1. Clone o repositório e acesse a pasta do projeto:
   ```bash
   git clone <URL_DO_SEU_REPOSITORIO>
   cd <NOME_DA_PASTA>
   ```
2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
3. Execute o script de análise (após garantir que `query_01.csv` e `query_02.csv` estão na pasta `dados/`):
   ```bash
   python analise_hr.py
   ```

---

## 6. Principais Resultados e Insights Obtidos

_(Preencha os valores exatos abaixo após rodar `python analise_hr.py` com seus CSVs exportados do FreeSQL)_

- **Assimetria Salarial (Média vs. Mediana):** A comparação entre a média geral (`[INSERIR VALOR]`) e a mediana (`[INSERIR VALOR]`) evidencia se a folha salarial é puxada para cima por cargos executivos de alta remuneração.
- **Integridade Referencial (`LEFT JOIN`):** O uso de `LEFT JOIN` permite identificar colaboradores sem departamento ou localização atribuída (`Sem Departamento` / `Sem Região`), apontando necessidade de saneamento cadastral no RH.
- **Dispersão por Setor e Região:** Os _boxplots_ demonstram diferenças na amplitude salarial entre departamentos operacionais e áreas executivas/comerciais, bem como a concentração de colaboradores por macrorregião.
- **Outliers:** A análise via IQR destaca os registros com salários acima do limite superior (`[INSERIR VALOR]`), correspondentes aos níveis de diretoria/presidência da base `HR`.

---

## 7. Sugestões de Melhoria para Futuras Versões

- Conectar o Python diretamente ao banco Oracle/FreeSQL via driver (`oracledb`) para automatizar a extração sem exportação manual de CSV.
- Cruzar o salário atual (`SALARY`) com o tempo de casa (`HIRE_DATE`) e o histórico de cargos (`HR.JOB_HISTORY`) para avaliar progressão de carreira.
- Construir um dashboard interativo (ex.: Streamlit ou Power BI) para filtros dinâmicos por país, cidade e cargo.
