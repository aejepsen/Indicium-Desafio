import io
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from google.colab import files

pd.set_option('display.float_format', '{:.2f}'.format)
# Upload — selecione: vendas_2023_2024.csv
up = files.upload()
PRODUTO_ID   = 54
PRODUTO_NOME = 'Motor de Popa Yamaha Evo Dash 155HP'

vendas = pd.read_csv(io.BytesIO(list(up.values())[0]))

def parse_date(d):
    for fmt in ('%Y-%m-%d', '%d-%m-%Y'):
        try: return pd.to_datetime(d, format=fmt)
        except: pass
    return pd.NaT

vendas['sale_date'] = vendas['sale_date'].apply(parse_date)

# Filtra o produto
df = vendas[vendas['id_product'] == PRODUTO_ID].copy()
print(f'Produto: {PRODUTO_NOME} (id={PRODUTO_ID})')
print(f'Transações encontradas: {len(df)}')
df[['sale_date','qtd','total']].sort_values('sale_date').head(5)
# Série diária contínua: dias sem venda = 0
date_range = pd.date_range(df['sale_date'].min(), '2024-01-31', freq='D')
daily = df.groupby('sale_date')['qtd'].sum().reindex(date_range, fill_value=0)
daily.index.name = 'data'

# Treino e teste
train = daily[daily.index <= '2023-12-31']
test  = daily[(daily.index >= '2024-01-01') & (daily.index <= '2024-01-31')]

print(f'Dias de treino: {len(train)}')
print(f'Dias de teste:  {len(test)}')
JANELA = 7

# Apenas dias com venda real no treino
sales_days = train[train > 0]

preds = []
for d in test.index:
    # Últimos 7 dias COM VENDA anteriores à data prevista (sem data leakage)
    janela = sales_days[sales_days.index < d].tail(JANELA)
    preds.append(janela.mean() if len(janela) > 0 else 0)

pred_series = pd.Series(preds, index=test.index, name='previsao')

resultado = pd.DataFrame({'real': test, 'previsao': pred_series})
resultado['erro_abs'] = (resultado['real'] - resultado['previsao']).abs()

mae = resultado['erro_abs'].mean()
print(f'MAE (Mean Absolute Error): {mae:.4f}')
resultado
fig, ax = plt.subplots(figsize=(12, 4))
ax.plot(resultado.index, resultado['real'],     label='Real',     color='steelblue', marker='o', markersize=4)
ax.plot(resultado.index, resultado['previsao'], label='Previsão', color='tomato',    linestyle='--', marker='x', markersize=4)
ax.set_title(f'Previsão vs Real — {PRODUTO_NOME}\nJaneiro 2024', fontsize=12, fontweight='bold')
ax.set_xlabel('Data')
ax.set_ylabel('Qtd vendida')
ax.legend()
ax.grid(axis='y', linestyle='--', alpha=0.5)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
semana1 = pred_series['2024-01-01':'2024-01-07']
soma_prev = round(semana1.sum())

print('Previsão diária — 01 a 07/Jan/2024:')
print(semana1.to_string())
print(f'\nSoma total da previsão (arredondada): {soma_prev} unidades')