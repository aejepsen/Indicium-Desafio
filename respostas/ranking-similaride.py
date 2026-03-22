# Upload: vendas_2023_2024.csv
from google.colab import files
uploaded = files.upload()
# Upload: produtos_raw.csv
from google.colab import files
uploaded = files.upload()
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

pd.set_option('display.float_format', '{:.4f}'.format)
vendas = pd.read_csv('vendas_2023_2024.csv')
produtos = pd.read_csv('produtos_raw.csv')

print("Vendas:", vendas.shape)
print(vendas.head(3))
print("\nProdutos:", produtos.shape)
print(produtos.head(3))
# Marca presença: 1 se o cliente comprou ao menos uma vez o produto
matriz_usuario_produto = (
    vendas
    .groupby(['id_client', 'id_product'])['qtd']
    .count()
    .unstack(fill_value=0)
    .clip(upper=1)  # Garante binário: qualquer contagem vira 1
)

print(f"Dimensões da matriz: {matriz_usuario_produto.shape[0]} clientes × {matriz_usuario_produto.shape[1]} produtos")
print(f"Soma total de interações: {int(matriz_usuario_produto.values.sum())}")
matriz_usuario_produto.head(5)
# Transpõe para Produto × Cliente e calcula similaridade de cosseno
matriz_produto_cliente = matriz_usuario_produto.T  # (n_produtos × n_clientes)

sim_matrix = cosine_similarity(matriz_produto_cliente)

# DataFrame indexado por id_produto
id_produtos = matriz_usuario_produto.columns.tolist()
df_sim = pd.DataFrame(sim_matrix, index=id_produtos, columns=id_produtos)

print(f"Matriz de similaridade: {df_sim.shape}")
df_sim.head(3)
# Localiza o id_produto do "GPS Garmin Vortex Maré Drift" no catálogo
produto_referencia_nome = 'GPS Garmin Vortex Maré Drift'
codigo_referencia = produtos.loc[produtos['name'] == produto_referencia_nome, 'code'].values[0]

print(f"Produto de referência: '{produto_referencia_nome}'")
print(f"code (id_produto) = {codigo_referencia}")
# Verifica se o produto de referência está na matriz (teve ao menos uma venda)
if codigo_referencia not in df_sim.index:
    raise ValueError(f"id_produto {codigo_referencia} não encontrado na matriz de vendas.")

# Pega a linha do produto de referência, remove ele mesmo, ordena decrescente
similaridades = df_sim.loc[codigo_referencia].drop(index=codigo_referencia).sort_values(ascending=False)

# Top 5
top5 = similaridades.head(5).reset_index()
top5.columns = ['id_produto', 'cosine_similarity']

# Enriquece com nome do produto
top5 = top5.merge(produtos[['code', 'name']], left_on='id_produto', right_on='code', how='left').drop(columns='code')
top5.index = range(1, 6)
top5.index.name = 'ranking'

print(f"\nTop 5 produtos mais similares a '{produto_referencia_nome}':\n")
print(top5.to_string())
mais_similar = top5.iloc[0]

print("=" * 55)
print(f"  id_produto mais similar : {int(mais_similar['id_produto'])}")
print(f"  Nome                    : {mais_similar['name']}")
print(f"  Cosine Similarity       : {mais_similar['cosine_similarity']:.4f}")
print("=" * 55)
