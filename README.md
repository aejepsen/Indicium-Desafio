# Desafio Técnico — Analytics Engineer Trainee · Indicium

**Autor:** Allan Jepsen
**Período dos dados:** Janeiro 2023 – Dezembro 2024
**Contexto:** Loja náutica com vendas de produtos eletrônicos, de propulsão e ancoragem

---

## Sumário

1. [Estrutura do Projeto](#estrutura-do-projeto)
2. [Fontes de Dados](#fontes-de-dados)
3. [Questões Resolvidas](#questões-resolvidas)
4. [Estratégias, Dificuldades e Soluções](#estratégias-dificuldades-e-soluções)
5. [Insights Obtidos](#insights-obtidos)
6. [Material Complementar](#material-complementar)
7. [Como Executar](#como-executar)

---

## Estrutura do Projeto

```
desafio/
├── datasets/
│   ├── vendas_2023_2024.csv
│   ├── produtos_raw.csv
│   ├── clientes_crm.json
│   └── custos_importacao.json
├── questoes/
│   └── Q-1.odt … Q-8.odt
├── respostas/
│   └── Q_1.ipynb … Q_8.ipynb          ← notebooks com outputs salvos
├── Q_1.ipynb … Q_8.ipynb              ← cópias prontas para Colab
├── gerar_apresentacao.py
└── Apresentacao_Indicium_Allan_Jepsen.pdf
```

---

## Fontes de Dados

| Arquivo | Descrição | Volume |
|---|---|---|
| `vendas_2023_2024.csv` | Transações de vendas com id_cliente, id_produto, quantidade, total e data | 9.895 registros × 6 colunas |
| `produtos_raw.csv` | Catálogo de produtos com nome, preço e categoria — dados sujos | 157 linhas brutas → 150 após limpeza |
| `clientes_crm.json` | Cadastro de clientes com nome, localização e e-mail | 49 registros |
| `custos_importacao.json` | Histórico de preços de importação em USD por produto (estrutura aninhada) | 150 produtos → 1.260 entradas normalizadas |

---

## Questões Resolvidas

| # | Tema | Resultado Principal |
|---|---|---|
| Q-1 | Análise exploratória de vendas | Ticket médio R$ 263.798 · mediana R$ 82.225 · 10,3% de outliers |
| Q-2 | Normalização de produtos | 7 duplicatas removidas · 39 variações de categoria reduzidas a 3 |
| Q-3 | Normalização de custos (JSON) | 1.260 entradas após expansão do campo aninhado `historic_data` |
| Q-4 | Impacto cambial nas vendas | 62,4% das transações com prejuízo · produto id 72 com 63,15% de perda |
| Q-5 | Segmentação de clientes fiéis | Top 10 por ticket médio · categoria mais comprada: Eletrônicos (5.376 un.) |
| Q-6 | Dimensão calendário / pior dia | Domingo é o pior dia (R$ 3,32M de média) |
| Q-7 | Previsão de demanda (forecasting) | Soma prevista jan/1–7: ~78 unidades (média móvel 7 dias) |
| Q-8 | Sistema de recomendação | id_produto 94 é o mais similar ao GPS Garmin Vortex Maré Drift (cos = 0,8696) |

---

## Estratégias, Dificuldades e Soluções

### Q-1 · Análise Exploratória

**Estratégia:** Aplicar estatísticas descritivas completas sobre `total` e investigar a distribuição com o método IQR para identificar outliers. Analisar os dois anos separadamente e depois em conjunto.

**Dificuldade:** A coluna `sale_date` continha dois formatos de data misturados no mesmo arquivo: `YYYY-MM-DD` (4.913 registros) e `DD-MM-YYYY` (4.982 registros). O `pd.to_datetime` com `infer_datetime_format` interpretava erroneamente parte das datas, produzindo valores incorretos silenciosamente — sem lançar exceção.

**Solução:** Implementar um parser por tentativa sequencial de formatos:

```python
def parse_date(d):
    for fmt in ['%Y-%m-%d', '%d-%m-%Y']:
        try:
            return pd.to_datetime(d, format=fmt)
        except:
            pass
    return pd.NaT
```

Esse padrão foi reutilizado em todas as questões subsequentes que envolviam datas de vendas.

---

### Q-2 · Normalização de Produtos

**Estratégia:** Padronizar a coluna `actual_category` tratando variações tipográficas, de acentuação e espaçamento. Converter a coluna `price` de string com prefixo `"R$ "` para `float64`. Ao final, remover duplicatas completas.

**Dificuldade:** A coluna de categoria tinha **39 variações distintas** para apenas 3 categorias válidas. Exemplos: `"E L E T R Ô N I C O S"`, `"Eletrunicos"`, `"Eletronicoz"`, `"eLeTrÔnIcOs"`, `"eletrônicos"`. Simples comparações de string não funcionariam.

**Solução:** Pipeline de normalização em camadas:

1. `.strip().lower()` — remove espaços e padroniza caixa
2. `unicodedata.normalize('NFKD')` + `.encode('ascii', 'ignore')` — remove acentos e espaços embutidos
3. Mapeamento por substring: se contém `"eletr"` → `"eletrônicos"`, se contém `"propuls"` → `"propulsão"`, se contém `"ancora"` → `"ancoragem"`

**Resultado:** 157 → 150 registros únicos após remoção de 7 duplicatas completas. Distribuição perfeitamente balanceada: 50 produtos por categoria.

---

### Q-3 · Normalização de Custos de Importação

**Estratégia:** Explorar a estrutura do JSON aninhado, identificar o campo `historic_data` como lista de dicionários dentro de cada produto e expandi-lo para formato tabular (uma linha por entrada histórica).

**Dificuldade:** O JSON tinha dois níveis de aninhamento. Cada produto continha uma lista `historic_data` com múltiplos registros históricos de preço em USD. Além disso, as datas estavam no formato `DD/MM/YYYY` — diferente do restante dos dados.

**Solução:** Uso de `json_normalize` com `record_path='historic_data'` combinado com `meta=['product_id', 'name']` para preservar os metadados do produto. As datas foram convertidas com `pd.to_datetime(format='%d/%m/%Y')`.

**Resultado:** 150 produtos × média de 8,4 entradas históricas = **1.260 registros** no arquivo final `custos_importacao_normalizado.csv`. O período coberto vai de agosto/2016 a abril/2025.

---

### Q-4 · Prejuízo por Variação Cambial

**Estratégia:** Cruzar três fontes de dados para calcular, para cada transação de venda, se o custo de importação convertido para BRL (na data da venda) superava o valor recebido.

**Dificuldades e soluções:**

**1. Cotação cambial histórica:**
Não havia câmbio pré-fornecido. A solução foi consumir a **API PTAX do Banco Central do Brasil** (`api.bcb.gov.br`) para buscar as cotações de todo o período 2023–2024 em uma única requisição. Fins de semana e feriados (dias sem cotação) foram tratados com `forward-fill` — usando a última cotação disponível.

**2. Custo vigente na data da venda (sem data leakage):**
O custo de importação variava ao longo do tempo (múltiplos registros com `start_date` por produto). A solução foi `pd.merge_asof` ordenado por data, que para cada venda encontra o **último custo cujo `start_date` é ≤ à `sale_date`** — garantindo que nenhum preço futuro contamine o cálculo.

```python
vendas_sorted = vendas.sort_values('sale_date')
custos_sorted = custos.sort_values('start_date')

merged = pd.merge_asof(
    vendas_sorted,
    custos_sorted,
    left_on='sale_date',
    right_on='start_date',
    by='id_product',
    direction='backward'
)
```

**3. Script SQL (Q4.1):**
Além do Python, foi implementado um script SQLite equivalente usando `CREATE TABLE`, `WITH` (CTE) e `JOIN` para demonstrar a mesma lógica em SQL puro.

**Resultado:** 6.172 transações (62,4%) vendidas abaixo do custo de importação. Todos os 150 produtos tiveram ao menos uma transação com prejuízo. O produto id 72 apresentou a maior perda percentual: **63,15%** — ou seja, a loja recebeu R$ 63,1M mas o custo de importação foi R$ 102,9M.

---

### Q-5 · Segmentação de Clientes Fiéis

**Estratégia:** Construir um perfil de lealdade multidimensional por cliente: receita total, frequência de compra, ticket médio e diversidade de categorias. Filtrar apenas clientes com diversidade ≥ 3 e rankear por ticket médio decrescente.

**Dificuldade:** Os dados de vendas não continham nome dos clientes — era necessário cruzar com `clientes_crm.json`. Além disso, as categorias nos produtos ainda tinham variações sujas que inflavam a contagem de diversidade artificialmente.

**Solução:** Aplicar o mesmo pipeline de normalização de categorias (Q-2) antes de calcular `nunique()` por cliente. O merge com CRM foi feito via `id_client` ↔ `code`.

**Resultado:** Top 10 clientes com ticket médio entre R$ 290k e R$ 335k, todos comprando das 3 categorias principais. Gabriela Barros Lacerda lidera com R$ 334.991 de ticket médio. A categoria mais comprada pelo grupo foi **Eletrônicos** (5.376 unidades).

---

### Q-6 · Dimensão Calendário e Pior Dia de Vendas

**Estratégia:** Gerar uma dimensão calendário completa (todos os 730 dias do período) para incluir dias sem nenhuma venda no cálculo das médias por dia da semana. Sem esse tratamento, dias com menos vendas mas de alto valor individual distorceriam o resultado.

**Dificuldade:** Uma simples agregação `groupby(dia_semana)` sobre as vendas reais ignoraria os dias sem transação, inflando artificialmente as médias dos dias com menor movimento. O domingo, por ter poucas vendas, poderia erroneamente parecer um dia de alto desempenho.

**Solução:** Geração de calendário via `pd.date_range` + `LEFT JOIN` com as vendas reais + `fillna(0)` para os dias sem transação. Em SQL, a solução equivalente usou uma CTE recursiva para gerar todas as datas:

```sql
WITH RECURSIVE calendario AS (
    SELECT MIN(sale_date) AS dt FROM vendas
    UNION ALL
    SELECT DATE(dt, '+1 day') FROM calendario WHERE dt < (SELECT MAX(sale_date) FROM vendas)
)
SELECT dia_semana, AVG(COALESCE(total_dia, 0)) AS media_vendas
FROM calendario
LEFT JOIN vendas_diarias USING (dt)
GROUP BY dia_semana
ORDER BY media_vendas;
```

**Resultado:** **Domingo é o pior dia** com média de R$ 3,32M — 11% abaixo do melhor dia (sexta-feira, R$ 3,72M). A diferença seria imperceptível sem o calendário completo.

---

### Q-7 · Previsão de Demanda

**Estratégia:** Construir uma baseline de forecasting por média móvel de 7 dias para o produto "Motor de Popa Yamaha Evo Dash 155HP" (id 54), prevendo as vendas de 1 a 7 de janeiro de 2024.

**Dificuldade:** O produto apresentava **demanda esparsa** — vendia em média a cada 5–7 dias, com longos intervalos sem nenhuma transação. Isso torna uma série diária contínua majoritariamente zeros, e a média móvel simples sobre os últimos 7 *dias do calendário* produziria previsões próximas de zero (pois a maioria dos dias seria zero).

**Solução:** Calcular a média móvel apenas sobre os **últimos 7 dias com venda efetiva**, preservando a informação real de demanda quando o produto foi transacionado:

```python
# Apenas dias com venda
dias_com_venda = serie[serie['qtd'] > 0].tail(7)
media_movel = dias_com_venda['qtd'].mean()  # ≈ 11,14 un/dia
```

**Limitação identificada:** A média móvel assume que o produto vende todos os dias, o que não corresponde à realidade (demanda esparsa). Um modelo mais adequado seria um **modelo de dois estágios**: primeiro estima P(ocorrer venda no dia), depois E[qtd | venda ocorreu].

**Resultado:** Soma prevista para jan/1–7 de 2024: **~78 unidades** (11,14 un/dia × 7 dias).

---

### Q-8 · Sistema de Recomendação por Similaridade

**Estratégia:** Implementar um sistema colaborativo item-item baseado em Similaridade de Cosseno. A ideia é identificar, para o "GPS Garmin Vortex Maré Drift", quais produtos são comprados pelo mesmo perfil de clientes.

**Processo em 3 etapas:**

1. **Matriz Usuário × Produto (binária):** Para cada par (cliente, produto), valor 1 se houve ao menos uma compra, 0 caso contrário. Quantidade ignorada.

```python
matriz = (
    vendas
    .groupby(['id_client', 'id_product'])['qtd']
    .count()
    .unstack(fill_value=0)
    .clip(upper=1)
)
```

2. **Cálculo da similaridade:** A matriz é transposta (Produto × Cliente) e a Similaridade de Cosseno é calculada entre todos os pares de produtos via `sklearn.metrics.pairwise.cosine_similarity`.

3. **Ranking:** A linha do produto de referência (id 27) na matriz de similaridade é extraída, o próprio produto é removido e os 5 maiores valores são exibidos com nome do produto.

**Dificuldade:** Garantir que o `code` do produto no catálogo (`produtos_raw.csv`) correspondesse ao `id_product` nas vendas — verificação necessária pois os dados vinham de fontes distintas.

**Limitação identificada:** **Cold-start problem** — produtos sem histórico de vendas não podem ser recomendados. Também não há distinção entre uma compra única e compras recorrentes (binarização).

**Resultado:**

| Ranking | id_produto | Produto | Similaridade |
|---|---|---|---|
| 1 | 94 | Motor de Popa Volvo Magnum 276HP | 0,8696 |
| 2 | 11 | GPS Furuno Swift Leviathan Poseidon | 0,8680 |
| 3 | 35 | Radar Furuno Swift | 0,8539 |
| 4 | 1 | Transponder AIS Maré Magnum | 0,8500 |
| 5 | 115 | Cabo de Nylon Delta Force Magnum Leviathan | 0,8500 |

---

## Insights Obtidos

### Risco Financeiro Crítico
> **62,4% das transações foram vendidas abaixo do custo de importação.** O produto id 72 acumulou R$ 39,8M em prejuízo sobre R$ 63,1M de receita (63,15% de perda). Isso aponta para uma ausência de mecanismo de precificação dinâmica atrelada à variação cambial — um risco sistêmico grave para um negócio que importa produtos em dólar e vende em real.

### Concentração em Clientes de Alto Valor
> Os 10 clientes mais fiéis têm ticket médio entre R$ 291k e R$ 335k e compraram das 3 categorias do catálogo, demonstrando engajamento amplo com a loja. A retenção desse grupo deve ser prioridade estratégica — programas de fidelidade personalizados poderiam elevar ainda mais o lifetime value.

### Assimetria Extrema na Distribuição de Vendas
> A razão entre média (R$ 263.798) e mediana (R$ 82.225) é de 3,2×, indicando forte assimetria positiva: a maioria das vendas é de baixo valor, mas um pequeno grupo de transações de altíssimo valor puxa a média para cima. Os 10,3% de outliers acima do limite IQR merecem análise separada para entender se são clientes institucionais, revendedores ou compras pontuais sazonais.

### Domingo é o Pior Dia — com Oportunidade
> Com média de R$ 3,32M, domingo é 11% abaixo de sexta-feira (R$ 3,72M). A diferença é modesta mas consistente ao longo de dois anos, sugerindo que ações comerciais direcionadas ao fim de semana (promoções, conteúdo, remarketing) poderiam converter dias ociosos em receita incremental.

### Padrão de Compra Cruzada Coerente
> A recomendação do Motor de Popa Volvo Magnum 276HP junto ao GPS Garmin Vortex Maré Drift (similaridade 0,8696) faz sentido semântico: ambos são equipamentos de navegação de alto valor comprados por perfis similares de clientes. Isso valida a qualidade da matriz de interação e a abordagem colaborativa.

### Qualidade de Dados como Pré-requisito
> Sem o tratamento adequado dos formatos de data mistos, 49% das datas seriam interpretadas incorretamente — tornando qualquer análise temporal inválida. Sem a normalização de categorias, a segmentação de clientes por diversidade produziria resultados inflados e incorretos. A qualidade de dados não é uma etapa opcional: é o fundamento de todas as análises.

---

## Material Complementar

| Arquivo | Descrição |
|---|---|
| `Apresentacao_Indicium_Allan_Jepsen.pdf` | Apresentação de 12 slides com análises e insights |
| `gerar_apresentacao.py` | Script Python (matplotlib) que gera o PDF programaticamente |

---

## Como Executar

Todos os notebooks foram desenvolvidos para **Google Colab**. Cada arquivo possui células `files.upload()` individuais para cada dataset necessário.

**Dependências:**
```
pandas
numpy
scikit-learn
matplotlib
requests  # Q-4: API PTAX BCB
```

**Ordem recomendada de execução:**

```
Q_1.ipynb  →  EDA + normalização de produtos
Q_2.ipynb  →  Validação da normalização
Q_3.ipynb  →  Normalização de custos_importacao.json
Q_4.ipynb  →  Análise de prejuízo cambial
Q_5.ipynb  →  Segmentação de clientes
Q_6.ipynb  →  Calendário e análise por dia da semana
Q_7.ipynb  →  Forecasting de demanda
Q_8.ipynb  →  Sistema de recomendação
```

> **Nota:** Q_4 requer conexão com a internet para acessar a API do Banco Central do Brasil.

---

*Desafio Técnico — Processo Seletivo Analytics Engineer Trainee · Indicium · Março 2026*
