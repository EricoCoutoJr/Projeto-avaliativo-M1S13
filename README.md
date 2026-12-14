# Análise Exploratória de Dados de Recursos Humanos (Esquema HR - FreeSQL)

**Aluno:** Erico Couto Jr.
**Turma:** Visualização de Dados e Business Intelligence [T4] — Módulo 1 (Semana 13)

---

## 1. Objetivo do Projeto

Realizar a extração, organização e Análise Exploratória de Dados (EDA) da base de Recursos Humanos (`HR`) disponível no ambiente **FreeSQL**. O projeto busca apoiar a tomada de decisão da área de RH por meio do diagnóstico da distribuição salarial da empresa, da comparação entre cargos, departamentos e macrorregiões geográficas, da identificação de valores atípicos (_outliers_) e da verificação da integridade cadastral dos colaboradores.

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

Para construir as análises, foram utilizadas seis tabelas do esquema `HR` do FreeSQL:

- **`HR.EMPLOYEES`**: Tabela central contendo dados cadastrais, cargo (`JOB_ID`), departamento (`DEPARTMENT_ID`) e remuneração (`SALARY`) dos 107 colaboradores da base.
- **`HR.DEPARTMENTS`**: Contém os nomes dos departamentos (`DEPARTMENT_NAME`) e o vínculo com sua localização física (`LOCATION_ID`).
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

## 4. Resumo das Consultas SQL e Tratamento da Base

Os dados foram extraídos diretamente do FreeSQL sem alterações manuais nos valores originais:

1. **`sql/query_01.sql` (Salário por Departamento e Cargo):**  
   Parte da tabela `HR.EMPLOYEES` aplicando dois `LEFT JOIN` (`HR.DEPARTMENTS` e `HR.JOBS`) e filtro `WHERE e.SALARY > 0`. A escolha pelo `LEFT JOIN` foi estratégica para preservar colaboradores sem departamento vinculado na base.
2. **`sql/query_02.sql` (Funcionários por Região e Localização):**  
   Relaciona `HR.EMPLOYEES` em cadeia por meio de quatro `LEFT JOIN` (`HR.DEPARTMENTS`, `HR.LOCATIONS`, `HR.COUNTRIES` e `HR.REGIONS`) com filtro `WHERE e.SALARY IS NOT NULL`, permitindo mapear a distribuição salarial por região geográfica.
3. **Tratamento no Python (`analise_hr.py`):**  
   Padronização dos cabeçalhos das colunas para maiúsculas, verificação de valores nulos e substituição explícita de registros sem vínculo por `"Sem Departamento"` e `"Sem Região"` para visibilidade nas visualizações gráficas.

---

## 5. Explicação da Análise em Python e Como Executar

O script `analise_hr.py` executa as seguintes etapas de Análise Exploratória de Dados (EDA):

1. Importação dos arquivos `dados/query_01.csv` e `dados/query_02.csv` utilizando a biblioteca `pandas`.
2. Cálculo das medidas de tendência central e dispersão (**contagem, média, mediana, valor mínimo e valor máximo**) no escopo geral, por departamento, por cargo e por região.
3. Detecção estatística de _outliers_ gerais pelo método do **Intervalo Interquartil (IQR)** (\(Q_3 + 1,5 \times IQR\)).
4. Geração e exportação automática de três gráficos de alta resolução na pasta `graficos/` utilizando `matplotlib` e `seaborn`.

### Pré-requisitos e Instruções de Execução

1. **Clonar o repositório:**
   ```bash
   git clone <URL_DO_SEU_REPOSITORIO>
   cd <NOME_DA_PASTA_DO_PROJETO>
   ```
2. **Instalar as dependências necessárias (Python 3.8+):**
   ```bash
   pip install -r requirements.txt
   ```
3. **Executar o script de análise (certifique-se de que `query_01.csv` e `query_02.csv` estejam na pasta `dados/`):**
   ```bash
   python analise_hr.py
   ```

---

## 6. Principais Resultados e Insights Obtidos

A partir das estatísticas descritivas e das visualizações geradas sobre os **107 registros** da base `HR`, destacam-se os seguintes achados:

### 6.1. Distribuição Geral dos Salários (Assimetria Positiva)

- **Amplitude Salarial:** Os salários da organização variam de um **mínimo de 2.100,00** (cargo de _Stock Clerk_) até um **máximo de 24.000,00** (cargo de _President_).
- **Média vs. Mediana:** A **média salarial geral (6.461,83)** encontra-se acima da **mediana (6.200,00)**, evidenciando uma distribuição assimétrica à direita (_positive skewness_). Conforme observado no histograma, há uma forte concentração de colaboradores na base operacional (com pico de frequência entre 2.100 e 4.000) e uma cauda longa formada por poucos cargos de liderança entre 17.000 e 24.000.

![Histograma de Salários](graficos/01_histograma_salarios.png)

### 6.2. Comparação por Departamento e Cargo

- **Destaque Executivo:** O departamento **Executive** opera em um patamar completamente isolado dos demais setores, com remunerações entre **17.000,00 e 24.000,00** (média de 19.333,33).
- **Maior Dispersão Interna:** Os departamentos de **Sales** e **Marketing** apresentam as maiores amplitudes interquartis (caixas mais largas no _boxplot_), refletindo a diferença estrutural entre cargos de execução (_Sales Representative_ / _Marketing Representative_) e gerência (_Sales Manager_ / _Marketing Manager_).
- **Setores Operacionais:** **Shipping** e **Purchasing** concentram os menores salários medianos da empresa (abaixo de 3.500,00), possuindo grande volume de funcionários na base operacional.

![Boxplot por Departamento](graficos/02_boxplot_departamento.png)

### 6.3. Padrões Geográficos por Região

- **Europe vs. Americas:** A região **Europe** apresenta uma mediana salarial consideravelmente superior (próxima a **9.000,00**) e distribuição concentrada entre 6.100,00 e 14.000,00, impulsionada pela operação comercial de vendas no Reino Unido (_Oxford_).
- **Polarização nas Americas:** A região **Americas** possui mediana baixa (próxima a **3.000,00**) devido à concentração de centros operacionais e administrativos nos EUA e Canadá, mas concentra todos os _outliers_ superiores da companhia (de 12.000,00 a 24.000,00), sediados na matriz executiva (_Seattle_).

![Boxplot por Região](graficos/03_boxplot_regiao.png)

### 6.4. Relevância dos Outliers e Integridade Cadastral

- **Identificação de Outliers:** No critério global pelo método IQR, o cargo de **President** (_Steven King_, salário de **24.000,00**) configura um _outlier_ global acima do limite superior da empresa. Além disso, o _boxplot_ departamental revela _outliers_ locais dentro de **Shipping**, **Purchasing**, **IT** e **Finance**, correspondentes aos respectivos gerentes de área cujo salário destoa da média de suas equipes operacionais.
- **Saneamento de Dados (`LEFT JOIN`):** A utilização de `LEFT JOIN` permitiu identificar **1 colaboradora sem departamento e sem região atribuída** (_Kimberely Grant_, salário de **7.000,00**), exibida nas categorias `"Sem Departamento"` e `"Sem Região"`. Em uma consulta com `INNER JOIN`, esse registro seria omitido silenciosamente, demonstrando a importância da modelagem relacional adequada para auditar falhas cadastrais no RH.

---

## 7. Sugestões de Melhoria para Futuras Versões

- **Conexão Direta ao Banco de Dados:** Implementar conexão direta via Python (`oracledb` / `sqlalchemy`) para automatizar a execução das queries e eliminar a etapa manual de exportação de arquivos CSV.
- **Análise de Enquadramento de Faixa (`JOBS`):** Comparar o `SALARY` atual de cada colaborador com os limites oficiais `MIN_SALARY` e `MAX_SALARY` da tabela `HR.JOBS` para verificar se há funcionários próximos ao teto ou abaixo do piso do cargo.
- **Análise Temporal e de Remuneração Variável:** Cruzar a data de admissão (`HIRE_DATE`) e o histórico de movimentações (`HR.JOB_HISTORY`) com o percentual de comissão (`COMMISSION_PCT`) para avaliar a remuneração total da equipe comercial e o tempo médio para promoção.
